import hashlib
import json
import os
import platform
import sys
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
import psutil
import sklearn
import torch
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from sklearn.metrics import (accuracy_score, confusion_matrix, f1_score,
                             precision_recall_fscore_support)
from sklearn.model_selection import StratifiedGroupKFold
from torchvision.datasets import FashionMNIST

CLASSES = ["T-shirt/top", "Trouser", "Pullover", "Dress", "Coat",
           "Sandal", "Shirt", "Sneaker", "Bag", "Ankle boot"]


def load_fashion_mnist(root):
    train = FashionMNIST(root, train=True, download=True)
    test = FashionMNIST(root, train=False, download=True)
    images = torch.cat([train.data, test.data]).numpy()
    labels = np.concatenate([train.targets.numpy(), test.targets.numpy()])
    part = np.array(["train"] * len(train) + ["test"] * len(test))
    ids = [f"train_{i:05d}" for i in range(len(train))] + [f"test_{i:05d}" for i in range(len(test))]
    meta = pd.DataFrame({"id": ids, "official_part": part, "label": labels})
    return images, meta


def file_md5(path):
    return hashlib.md5(Path(path).read_bytes()).hexdigest()


def image_hashes(images):
    return [hashlib.sha1(img.tobytes()).hexdigest() for img in images]


def _distances(x, sq, start, stop):
    d = sq[start:stop, None] + sq[None, :] - 2 * x[start:stop] @ x.T
    return (d.clamp(min=0) / x.shape[1]).sqrt()


def nearest_neighbours(images, batch=2048):
    device = "cuda" if torch.cuda.is_available() else "cpu"
    x = torch.from_numpy(images.reshape(len(images), -1)).float().to(device) / 255
    sq = (x * x).sum(1)
    dist = np.empty(len(x), dtype=np.float32)
    idx = np.empty(len(x), dtype=np.int64)
    for s in range(0, len(x), batch):
        e = min(s + batch, len(x))
        d = _distances(x, sq, s, e)
        d[torch.arange(e - s), torch.arange(s, e)] = float("inf")
        v, i = d.min(1)
        dist[s:e] = v.cpu().numpy()
        idx[s:e] = i.cpu().numpy()
    return dist, idx


def close_pairs(images, threshold, batch=2048):
    device = "cuda" if torch.cuda.is_available() else "cpu"
    x = torch.from_numpy(images.reshape(len(images), -1)).float().to(device) / 255
    sq = (x * x).sum(1)
    rows, cols, vals = [], [], []
    for s in range(0, len(x), batch):
        e = min(s + batch, len(x))
        d = _distances(x, sq, s, e)
        r, c = torch.nonzero(d <= threshold, as_tuple=True)
        r = r + s
        keep = r < c
        rows.append(r[keep].cpu().numpy())
        cols.append(c[keep].cpu().numpy())
        vals.append(d[r[keep] - s, c[keep]].cpu().numpy())
    return pd.DataFrame({"i": np.concatenate(rows), "j": np.concatenate(cols),
                         "rmse": np.concatenate(vals)})


def _shift(images, dy, dx):
    out = np.zeros_like(images)
    h, w = images.shape[1:]
    out[:, max(dy, 0):h + min(dy, 0), max(dx, 0):w + min(dx, 0)] = \
        images[:, max(-dy, 0):h + min(-dy, 0), max(-dx, 0):w + min(-dx, 0)]
    return out


def transformed_pairs(images, threshold, max_shift=2, batch=2048):
    device = "cuda" if torch.cuda.is_available() else "cpu"
    x = torch.from_numpy(images.reshape(len(images), -1)).float().to(device) / 255
    sq = (x * x).sum(1)

    variants = {"hflip": images[:, :, ::-1]}
    for dy in range(-max_shift, max_shift + 1):
        for dx in range(-max_shift, max_shift + 1):
            if dy or dx:
                variants[f"shift({dy},{dx})"] = _shift(images, dy, dx)

    found = []
    for name, v in variants.items():
        q = torch.from_numpy(np.ascontiguousarray(v).reshape(len(v), -1)).float().to(device) / 255
        qs = (q * q).sum(1)
        for s in range(0, len(q), batch):
            e = min(s + batch, len(q))
            d = ((qs[s:e, None] + sq[None, :] - 2 * q[s:e] @ x.T).clamp(min=0) / x.shape[1]).sqrt()
            d[torch.arange(e - s), torch.arange(s, e)] = float("inf")
            r, c = torch.nonzero(d <= threshold, as_tuple=True)
            if len(r):
                found.append(pd.DataFrame({"i": (r + s).cpu().numpy(), "j": c.cpu().numpy(),
                                           "rmse": d[r, c].cpu().numpy(), "transform": name}))
    if not found:
        return pd.DataFrame(columns=["i", "j", "rmse", "transform"])
    out = pd.concat(found, ignore_index=True)
    out[["i", "j"]] = np.sort(out[["i", "j"]].values, axis=1)
    return out.sort_values("rmse").drop_duplicates(["i", "j"]).reset_index(drop=True)


def duplicate_groups(n, pairs):
    graph = coo_matrix((np.ones(len(pairs)), (pairs["i"], pairs["j"])), shape=(n, n))
    _, comp = connected_components(graph, directed=False)
    return comp


def make_split(meta, n_folds=6, seed=42):
    meta = meta.copy()
    test_groups = set(meta.loc[meta.official_part == "test", "group_id"])
    meta["split"] = "test"
    is_train = meta.official_part == "train"
    leaked = is_train & meta.group_id.isin(test_groups)
    meta.loc[leaked, "split"] = "excluded"

    pool = meta[is_train & ~leaked]
    sgkf = StratifiedGroupKFold(n_splits=n_folds, shuffle=True, random_state=seed)
    _, val_pos = next(sgkf.split(pool, pool.label, pool.group_id))
    meta.loc[pool.index, "split"] = "train"
    meta.loc[pool.index[val_pos], "split"] = "validation"
    return meta


def load_train_val(data_dir, split_dir):
    """Load only train and validation splits from FashionMNIST(train=True) with integrity checks."""
    data_dir = Path(data_dir)
    split_dir = Path(split_dir)
    info = json.loads((split_dir / "split_info.json").read_text(encoding="utf-8"))

    train_ds = FashionMNIST(data_dir, train=True, download=True)
    raw_dir = data_dir / "FashionMNIST" / "raw"
    for fname in ("train-images-idx3-ubyte.gz", "train-labels-idx1-ubyte.gz"):
        assert file_md5(raw_dir / fname) == info["raw_md5"][fname], f"MD5 mismatch for {fname}"

    train_df = pd.read_csv(split_dir / "train_ids.csv")
    val_df = pd.read_csv(split_dir / "validation_ids.csv")

    assert train_df["id"].str.startswith("train_").all()
    assert val_df["id"].str.startswith("train_").all()
    assert set(train_df["id"]).isdisjoint(set(val_df["id"]))
    assert set(train_df["group_id"]).isdisjoint(set(val_df["group_id"]))
    assert len(train_df) == info["counts"]["train"]["examples"]
    assert train_df["group_id"].nunique() == info["counts"]["train"]["groups"]
    assert len(val_df) == info["counts"]["validation"]["examples"]
    assert val_df["group_id"].nunique() == info["counts"]["validation"]["groups"]

    raw_images = train_ds.data.numpy()
    raw_labels = train_ds.targets.numpy()

    def _slice(df):
        idx = df["id"].str.slice(6).astype(int).to_numpy()
        x = raw_images[idx]
        y = raw_labels[idx].astype(np.int64)
        assert np.array_equal(y, df["label"].to_numpy())
        return x, y, df

    return _slice(train_df), _slice(val_df)


def flatten_and_scale(images):
    """Flatten (N, H, W) uint8 images to (N, H*W) float32 scaled to [0, 1]."""
    return np.asarray(images, dtype=np.float32).reshape(len(images), -1) / 255.0


def evaluate_predictions(y_true, y_pred, classes=CLASSES):
    """Compute macro-F1, accuracy, per-class metrics, and confusion matrix."""
    prec, rec, f1, sup = precision_recall_fscore_support(
        y_true, y_pred, labels=list(range(len(classes))), zero_division=0
    )
    per_class = {
        name: {
            "precision": float(prec[i]),
            "recall": float(rec[i]),
            "f1": float(f1[i]),
            "support": int(sup[i]),
        }
        for i, name in enumerate(classes)
    }
    cm = confusion_matrix(y_true, y_pred, labels=list(range(len(classes))))
    return {
        "macro_f1": float(f1_score(y_true, y_pred, average="macro", zero_division=0)),
        "accuracy": float(accuracy_score(y_true, y_pred)),
        "per_class": per_class,
        "confusion_matrix": cm.tolist(),
    }


def save_validation_results(name, ids, y_true, y_pred, metrics, out_dir, y_proba=None):
    """Save validation metrics JSON and per-example predictions CSV."""
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / f"{name}_metrics.json").write_text(
        json.dumps(metrics, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    pred_df = pd.DataFrame({
        "id": np.asarray(ids),
        "true_label": np.asarray(y_true, dtype=int),
        "pred_label": np.asarray(y_pred, dtype=int),
    })
    if y_proba is not None:
        pred_arr = np.asarray(y_pred, dtype=int)
        pred_df["pred_prob"] = np.round(y_proba[np.arange(len(pred_arr)), pred_arr], 6)
    pred_df.to_csv(out_dir / f"{name}_predictions.csv", index=False)


def hardware_info():
    """Collect Python, library versions, CPU, and RAM details."""
    cpu_name = platform.processor() or platform.machine()
    if sys.platform == "win32":
        try:
            import winreg
            with winreg.OpenKey(
                winreg.HKEY_LOCAL_MACHINE,
                r"HARDWARE\DESCRIPTION\System\CentralProcessor\0",
            ) as key:
                cpu_name = str(winreg.QueryValueEx(key, "ProcessorNameString")[0]).strip()
        except OSError:
            pass
    return {
        "python": platform.python_version(),
        "os": platform.platform(),
        "cpu": cpu_name,
        "cpu_cores_physical": psutil.cpu_count(logical=False),
        "cpu_threads_logical": os.cpu_count(),
        "ram_gb": round(psutil.virtual_memory().total / (1024 ** 3), 1),
        "device": "cpu",
        "versions": {
            "scikit_learn": sklearn.__version__,
            "numpy": np.__version__,
            "pandas": pd.__version__,
            "joblib": joblib.__version__,
            "psutil": psutil.__version__,
        },
    }
