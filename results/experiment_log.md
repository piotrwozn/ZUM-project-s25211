# Dziennik eksperymentów

Wszystkie poniższe wpisy dotyczą wyłącznie zbioru `validation` (`9 986` obrazów w `9 960` grupach) po trenowaniu na `train` (`49 926` obrazów w `49 798` grupach, podział zamrożony w commicie `069140e`, tag `task-1`). Zbiór `final test` pozostaje nieużywany (`"final_test_used": false`).

## Wpis: Trivial baseline — DummyClassifier (most_frequent)

* Data: 2026-11-28
* Zadanie: 2
* Poziom (A, B albo C): A (trivial baseline)
* Cel albo hipoteza: ustalić minimalny punkt odniesienia bez uczenia wzorców z obrazu (przewidywanie najczęstszej klasy z `train`, przy niemal idealnie zbalansowanym rozkładzie jest to `Sneaker`, 5000 przykładów na `train` ex aequo z `Ankle boot`).
* Reprezentacja i preprocessing: bezstanowe spłaszczenie 28 × 28 → 784 i skalowanie `/ 255.0` do `[0, 1]` w `Pipeline` (`flatten_and_scale` w `FunctionTransformer`).
* Model i hiperparametry: `DummyClassifier(strategy="most_frequent")` (dodatkowo kontrolnie uruchomiono `DummyClassifier(strategy="stratified", random_state=42)` jako próg losowego zgadywania zgodnie z rozkładem klas).
* Co jest zamrożone, a co trenowane: brak uczonych parametrów reprezentacji; `DummyClassifier` wyznacza jedynie rozkład/dominantę klas wyłącznie na `train`.
* Sposób wyboru hiperparametrów (na validation albo walidacją krzyżową w obrębie train): brak strojenia (pojedyncza ustalona strategia).
* Seed: 42
* Wynik na validation (metryka główna i pomocnicze): `macro-F1 = 0.0182`, `accuracy = 0.1001` (`Sneaker` F1 = `0.1820`, pozostałe 9 klas `0.0000`). Wariant kontrolny `stratified`: `macro-F1 = 0.1032`, `accuracy = 0.1032`.
* Koszt (czas, sprzęt, pamięć): `fit = 0.1833 s`, `predict(validation) = 0.0274 s`, `RSS = 958.7 MB` (cały proces Python z bazowymi ~805 MB bibliotek `torch`/`torchvision`; przyrost `ΔRSS = 153.7 MB`, szczytowe alokacje `tracemalloc` w `fit = 298.7 MB` z bufora `float32`); sprzęt: CPU Intel Core i9-14900K (24 rdzenie / 32 wątki), 63.7 GB RAM, bez GPU (`Python 3.13.17`, `scikit-learn 1.9.1`).
* Pliki z wynikami w `results/`: `validation/dummy_most_frequent_metrics.json`, `validation/dummy_most_frequent_predictions.csv` (oraz pomocniczo `validation/dummy_stratified_metrics.json`, `validation/dummy_stratified_predictions.csv`).
* Commit: tag `task-2` (podział z commita `069140e`, tag `task-1`).
* Wnioski: wynik `most_frequent` wyraźnie pokazuje, dlaczego `macro-F1` jest surowszą miarą niż `accuracy` (ignorowanie 9 z 10 klas obniża wynik do `0.0182`), a `stratified` wyznacza poziom losowego trafiania (`~0.10`).

## Wpis: Poziom A — piksele [0, 1] i LogisticRegression (L-BFGS)

* Data: 2026-11-28
* Zadanie: 2
* Poziom (A, B albo C): A
* Cel albo hipoteza: sprawdzić, jaką jakość na `validation` daje prosty klasyfikator liniowy na znormalizowanej jasności i położeniu pikseli oraz w jakich klasach występują błędy przed porównaniem z MobileNetV3 w Zadaniu 3.
* Reprezentacja i preprocessing: spłaszczenie 28 × 28 → 784 i skalowanie `/ 255.0` do `[0, 1]` w `Pipeline` (`FunctionTransformer(flatten_and_scale)`). Świadomie pominięto `StandardScaler` (wszystkie piksele mają tę samą skalę `[0, 1]`, a na samym `train` 11/784 pikseli brzegowych ma `std < 0.01` i 49/784 ma `std < 0.05`, więc standaryzacja wzmacniałaby szum tła), PCA oraz augmentacje.
* Model i hiperparametry: `LogisticRegression(C=0.1, solver="lbfgs", max_iter=1000, random_state=42)` z domyślną regularyzacją L2 (`l1_ratio=0.0`); zbieżność osiągnięta w `309` iteracjach bez ostrzeżeń (`converged=true`).
* Co jest zamrożone, a co trenowane: reprezentacja pikseli `[0, 1]` jest stała i bezstanowa; wagi i wyrazy wolne regresji logistycznej trenowane są wyłącznie na `train`.
* Sposób wyboru hiperparametrów (na validation albo walidacją krzyżową w obrębie train): wybór `C ∈ {0.01, 0.1, 1.0, 10.0}` po najwyższym `macro-F1` na `validation` (przy remisie mniejsze `C`). Wyniki na `validation`: `C=0.01 → 0.8483` (`acc=0.8488`, `train=0.8570`, `185` iter., `6.34 s`), `C=0.1 → 0.8527` (`acc=0.8534`, `train=0.8737`, `309` iter., `10.23 s`), `C=1.0 → 0.8498` (`acc=0.8504`, `train=0.8830`, `637` iter., `33.89 s`), `C=10.0 → 0.8439` (`acc=0.8446`, `train=0.8868`, `940` iter., `62.01 s`).
* Seed: 42
* Wynik na validation (metryka główna i pomocnicze): `macro-F1 = 0.8527` (`0.852681`), `accuracy = 0.8534` (`0.853395`); na `train`: `macro-F1 = 0.8737`, `accuracy = 0.8743`. Najsilniejsze klasy (F1): `Trouser` `0.9708`, `Bag` `0.9518`, `Ankle boot` `0.9388`, `Sandal` `0.9274`, `Sneaker` `0.9262`, `Dress` `0.8809`; najsłabsze: `Shirt` `0.6103` (`recall=0.5746`), `Pullover` `0.7436`, `Coat` `0.7632`, `T-shirt/top` `0.8137`.
* Koszt (czas, sprzęt, pamięć): trening wybranego modelu `C=0.1`: `10.226 s` (cała siatka 4 wartości: `112.5 s`), predykcja na `validation`: `0.0353 s`, `RSS = 1022.3 MB` (`ΔRSS = 217.3 MB` względem stanu bazowego po wczytaniu danych, czyli ok. `63.6 MB` narzutu ponad `DummyClassifier`; szczytowe alokacje `tracemalloc` w `fit = 298.6 MB`), rozmiar zapisanego `Pipeline` (`baseline_logreg.joblib`): `31.9 KB`; sprzęt: CPU Intel Core i9-14900K (24 rdzenie / 32 wątki), 63.7 GB RAM, bez GPU (`Python 3.13.17`, `scikit-learn 1.9.1`).
* Pliki z wynikami w `results/`: `validation/baseline_logreg_metrics.json`, `validation/baseline_logreg_predictions.csv`, `validation/baseline_logreg_grid.csv`, `validation/baseline_logreg_confusion_matrix.csv`, `validation/baseline_logreg.joblib`.
* Commit: tag `task-2` (podział z commita `069140e`, tag `task-1`).
* Wnioski: prosty model liniowy na surowych pikselach osiąga `0.8527` `macro-F1` i dobrze rozróżnia klasy o charakterystycznej sylwetce (`Trouser`, `Bag`, obuwie). Spośród `1 464` błędów aż `906` (`61.9%`) stanowią pomyłki w obrębie czterech klas górnej garderoby (`Shirt`, `T-shirt/top`, `Pullover`, `Coat`), a `194` (`13.3%`) przypada na klaster obuwia (`Sandal`, `Sneaker`, `Ankle boot`, np. płaskie sandały mylone ze sneakersami).


## Wpis: Poziom B — zamrożony MobileNetV3 Small (IMAGENET1K_V1) + StandardScaler + LogisticRegression (L-BFGS)

* Data: 2026-12-05
* Zadanie: 3
* Poziom (A, B albo C): B
* Cel albo hipoteza: sprawdzić, czy 576-wymiarowa reprezentacja z zamrożonego encodera `MobileNetV3 Small` (`IMAGENET1K_V1`) w połączeniu z tą samą głowicą liniową (`LogisticRegression`) poprawi `macro-F1` na `validation` względem baseline na surowych pikselach (`0.8527`) mimo silnego przesunięcia domeny i rozdzielczości (`28 × 28` skala szarości vs `224 × 224` RGB ImageNet).
* Reprezentacja i preprocessing: obrazy `28 × 28` skalowane do `[0, 1]`, powiększane dwuliniowo (`bilinear`) bezpośrednio do `224 × 224` (bez `CenterCrop`, aby nie ucinać krawędzi produktów), powielane do 3 kanałów RGB i normalizowane statystykami ImageNet (`mean=[0.485, 0.456, 0.406]`, `std=[0.229, 0.224, 0.225]`). Ekstrakcja przez `model.features` + `AdaptiveAvgPool2d(1)` w trybie `eval()` (`torch.no_grad()`) daje 576-wymiarowy wektor cech (`float32`, bez `NaN`/`Inf`, `std` na `train` od `0.0194` do `0.8587`, iloraz `44.3×`). W `Pipeline` zastosowano `StandardScaler` dopasowany wyłącznie na `train`.
* Model i hiperparametry: `Pipeline([("scaler", StandardScaler()), ("clf", LogisticRegression(C=0.1, solver="lbfgs", max_iter=1000, random_state=42))])`; zbieżność w `168` iteracjach bez ostrzeżeń (`converged=true`).
* Co jest zamrożone, a co trenowane: zamrożony cały encoder `mobilenet_v3_small.features` (`927 008` parametrów, `requires_grad=False`, `eval()`), głowica ImageNet (`1 615 848` parametrów) pominięta; trenowane wyłącznie na `train` są `StandardScaler` (`1 152` parametry) i `LogisticRegression` (`5 770` parametrów), łącznie `6 922` parametry.
* Sposób wyboru hiperparametrów (na validation albo walidacją krzyżową w obrębie train): wybór `C ∈ {0.01, 0.1, 1.0, 10.0}` po najwyższym `macro-F1` na `validation` (identyczna siatka i reguła jak w Zadaniu 2). Wyniki na `validation`: `C=0.01 → 0.9139` (`acc=0.9145`, `train=0.9314`, `169` iter., `2.40 s`), `C=0.1 → 0.9151` (`acc=0.9155`, `train=0.9426`, `168` iter., `2.31 s`), `C=1.0 → 0.9115` (`acc=0.9119`, `train=0.9465`, `315` iter., `4.18 s`), `C=10.0 → 0.9105` (`acc=0.9109`, `train=0.9476`, `463` iter., `6.19 s`).
* Seed: 42
* Wynik na validation (metryka główna i pomocnicze): `macro-F1 = 0.9151` (`0.915070`, `+0.0624` vs baseline), `accuracy = 0.9155` (`0.915482`); na `train`: `macro-F1 = 0.9426`, `accuracy = 0.9428`. F1 per klasa (vs baseline): `Bag` `0.9870` (`+0.0351`), `Trouser` `0.9863` (`+0.0156`), `Sandal` `0.9780` (`+0.0506`), `Ankle boot` `0.9662` (`+0.0274`), `Sneaker` `0.9628` (`+0.0366`), `Dress` `0.9078` (`+0.0269`), `Pullover` `0.8703` (`+0.1266`), `T-shirt/top` `0.8696` (`+0.0559`), `Coat` `0.8576` (`+0.0944`), `Shirt` `0.7650` (`+0.1547`).
* Koszt (czas, sprzęt, pamięć): ekstrakcja cech na Apple Silicon MPS: `31.20 s` (`train`) + `6.24 s` (`validation`); dopasowanie `Pipeline` (`C=0.1`) na CPU: `2.31 s` (cała siatka 4 wartości `C`: `15.09 s`), predykcja na `validation` z gotowych cech: `0.0052 s`; `RSS = 916.8 MB` (`ΔRSS = 343.2 MB` względem `573.6 MB` bazowego, `fit_peak_alloc = 247.0 MB`); rozmiar `Pipeline` (`pretrained_mobilenetv3_logreg.joblib`): `37.4 KB` (plus `9.83 MB` zamrożonych wag `mobilenet_v3_small-047dcff4.pth`); sprzęt: Apple Silicon MPS + CPU (`12` rdzeni, `18.0 GB` RAM, `macOS arm64`, `Python 3.12.16`, `torch 2.14.1`, `torchvision 0.29.1`, `scikit-learn 1.9.1`).
* Pliki z wynikami w `results/`: `validation/pretrained_mobilenetv3_logreg_metrics.json`, `validation/pretrained_mobilenetv3_logreg_predictions.csv`, `validation/pretrained_mobilenetv3_logreg_grid.csv`, `validation/pretrained_mobilenetv3_logreg_confusion_matrix.csv`, `validation/pretrained_mobilenetv3_logreg.joblib` (oraz lokalny cache cech poza git: `data/features/mobilenet_v3_small_train_val.npz`).
* Commit: tag `task-3` (podział z commita `069140e`, tag `task-1`).
* Wnioski: zamrożony `MobileNetV3 Small` wyraźnie wygrywa z baseline na surowych pikselach (`0.9151` vs `0.8527`, poprawa we wszystkich 10 klasach, `941` błędów naprawionych vs `321` regresji). Największy zysk pojawił się w klasach górnej garderoby (`Shirt` `+15.5 p.p.`, `Pullover` `+12.7 p.p.`, `Coat` `+9.4 p.p.`), a 3 z 5 analizowanych błędów z Zadania 2 zostały naprawione (`train_49500`, `train_15570`, `train_52717`). Nadal jednak `538 / 844` (`63.7%`) błędów skupia się w klastrze górnej garderoby, co motywuje sprawdzenie nieliniowej głowy MLP w Zadaniu 4.


## Wpis: Poziom C — zamrożony MobileNetV3 Small + StandardScaler + MLP(256, ReLU, alpha=0.01)

* Data: 2026-12-05
* Zadanie: 4
* Poziom (A, B albo C): C
* Cel albo hipoteza: zweryfikować pre-rejestrowaną hipotezę (commit `a064451`), czy zastąpienie regresji logistycznej małą jednowarstwową siecią MLP (`ReLU`, L2, early stopping wyłącznie wewnątrz `train`) na tych samych 576 zapisanych cechach z zamrożonego `MobileNetV3 Small` poprawi `validation macro-F1` co najmniej do `0.9221` (`+0.0070` ponad `0.9151`) i zmniejszy liczbę błędów w klastrze górnej garderoby poniżej `538`.
* Reprezentacja i preprocessing: dokładnie te same zapisane 576-wymiarowe cechy z zamrożonego `MobileNetV3 Small` (`IMAGENET1K_V1`) co w Zadaniu 3 (`data/features/mobilenet_v3_small_train_val.npz`), standaryzowane przez `StandardScaler` w `Pipeline` wyłącznie na `train`.
* Model i hiperparametry: `Pipeline([("scaler", StandardScaler()), ("clf", MLPClassifier(hidden_layer_sizes=(256,), activation="relu", solver="adam", alpha=0.01, batch_size=256, learning_rate_init=1e-3, max_iter=100, early_stopping=True, validation_fraction=0.1, n_iter_no_change=10, random_state=42))])`; zbieżność w `41` epokach bez ostrzeżeń (`converged=true`).
* Co jest zamrożone, a co trenowane: zamrożony encoder `MobileNetV3 Small` (`927 008` parametrów, cechy z Zadania 3); trenowane wyłącznie na `train` są `StandardScaler` (`1 152` parametry) i `MLPClassifier(256)` (`150 282` parametry), łącznie `151 434` parametry.
* Sposób wyboru hiperparametrów (na validation albo walidacją krzyżową w obrębie train): wybór najlepszej z 4 pre-rejestrowanych konfiguracji po najwyższym `macro-F1` na `validation` (wewnętrzny `early_stopping` używa wyłącznie 10% `train`). Wyniki na `validation`: `(128,), alpha=0.01 → 0.9165` (`acc=0.9167`, `train=0.9701`, `516` błędów górnej garderoby, `21` epok, `3.26 s`), `(128,), alpha=0.1 → 0.9193` (`acc=0.9196`, `train=0.9623`, `508` błędów, `19` epok, `2.86 s`), `(256,), alpha=0.01 → 0.9245` (`acc=0.9247`, `train=0.9936`, `467` błędów, `41` epok, `8.52 s`), `(256,), alpha=0.1 → 0.9187` (`acc=0.9193`, `train=0.9816`, `514` błędów, `27` epok, `5.67 s`).
* Seed: 42
* Wynik na validation (metryka główna i pomocnicze): `macro-F1 = 0.9245` (`0.924464`, `+0.0094` vs Zadanie 3, `+0.0718` vs baseline), `accuracy = 0.9247` (`0.924695`); na `train`: `macro-F1 = 0.9936`, `accuracy = 0.9936`. F1 per klasa (vs Zadanie 3): `Trouser` `0.9904` (`+0.0041`), `Bag` `0.9895` (`+0.0025`), `Sandal` `0.9841` (`+0.0060`), `Ankle boot` `0.9646` (`-0.0017`), `Sneaker` `0.9623` (`-0.0004`), `Dress` `0.9125` (`+0.0046`), `Pullover` `0.8941` (`+0.0238`), `Coat` `0.8892` (`+0.0317`), `T-shirt/top` `0.8710` (`+0.0014`), `Shirt` `0.7870` (`+0.0220`).
* Koszt (czas, sprzęt, pamięć): ponowne użycie zapisanych cech z Zadania 3 (`31.20 s` `train` + `6.24 s` `validation` na MPS); trening wybranego MLP na CPU: `8.52 s` (cała siatka 4 konfiguracji: `20.32 s`), predykcja na `validation`: `0.0082 s`; `RSS = 1199.4 MB` (`ΔRSS = 383.7 MB` względem `815.7 MB` bazowego, `fit_peak_alloc = 247.0 MB`); rozmiar `Pipeline` (`extension_mobilenetv3_mlp.joblib`): `1 783.8 KB` (`1.74 MB`, plus `9.83 MB` wag encodera); sprzęt: CPU `macOS arm64` (`12` rdzeni, `18.0 GB` RAM, `Python 3.12.16`, `scikit-learn 1.9.1`).
* Pliki z wynikami w `results/`: `validation/extension_mobilenetv3_mlp_metrics.json`, `validation/extension_mobilenetv3_mlp_predictions.csv`, `validation/extension_mobilenetv3_mlp_grid.csv`, `validation/extension_mobilenetv3_mlp_confusion_matrix.csv`, `validation/extension_mobilenetv3_mlp.joblib`.
* Commit: tag `task-4` (hipoteza i kryterium pre-rejestrowane wcześniej w commicie `a064451`, podział z commita `069140e`, tag `task-1`).
* Wnioski: hipoteza się potwierdziła (`0.9245 ≥ 0.9221`, błędy w klastrze górnej garderoby spadły z `538` do `467`, największe zyski w `Coat`, `Pullover` i `Shirt`, `311` naprawionych błędów vs `219` regresji względem Zadania 3). Wynik pozostaje jednak estymatą deweloperską z jednego seeda (`42`) przy widocznej luce `train`–`val` (`0.9936` vs `0.9245`) i nadal `62.1%` błędów w klastrze górnej garderoby.


## Wpis: Final test — zamrożony system poziomu C (`extension_mobilenetv3_mlp`)

* Data: 2026-12-05
* Zadanie: 5
* Poziom (A, B albo C): C (finalny system zamrożony w `final_system.md`, tag `final-freeze`, commit `211c6a9`)
* Cel albo hipoteza: jednorazowa, niezależna ocena generalizacji wybranego i zamrożonego systemu `extension_mobilenetv3_mlp` na zamrożonym w Zadaniu 1 zbiorze `final test` (`10 000` obrazów w `9 990` grupach), bez ponownego trenowania ani jakichkolwiek zmian modelu.
* Reprezentacja i preprocessing: identyczne jak w Zadaniach 3 i 4 (`28 × 28` → `224 × 224` bilinear bez `CenterCrop` → 3 kanały RGB → normalizacja ImageNet → zamrożony `MobileNetV3 Small` `IMAGENET1K_V1` `features` + `AdaptiveAvgPool2d(1)` → `576` cech → `StandardScaler` wewnątrz zapisanego `Pipeline`).
* Model i hiperparametry: dokładnie ten sam zapisany plik `results/validation/extension_mobilenetv3_mlp.joblib` (zweryfikowana suma SHA-256: `64800bc657a1d107f6054e6d36538cfab0c410511af3208d5d3f1be30820c73f`), bez ponownego trenowania (`retrained_after_selection=false`).
* Co jest zamrożone, a co trenowane: cały system jest zamrożony (`0` trenowanych parametrów w Zadaniu 5).
* Sposób wyboru hiperparametrów: brak — system został zamrożony w tagu `final-freeze` wyłącznie na podstawie wyników z `validation`.
* Seed: 42
* Wynik na `final test` (metryka główna i pomocnicze): **`macro-F1 = 0.9241`** (`0.924055`, różnica wobec `validation`: `-0.0004` / `-0.04 p.p.`), **`accuracy = 0.9241`** (`759` błędów na `10 000` obrazach). F1 per klasa: `Bag 0.9875`, `Trouser 0.9859`, `Sandal 0.9820`, `Ankle boot 0.9666`, `Sneaker 0.9625`, `Dress 0.9088`, `Pullover 0.8971`, `Coat 0.8940`, `T-shirt/top 0.8808`, `Shirt 0.7754`.
* Koszt (czas, sprzęt, pamięć): ekstrakcja cech `final test` (`10 000` obrazów) na Apple Silicon MPS: `6.71 s`, predykcja `Pipeline` na CPU: `0.0253 s`, łącznie **`6.74 s`** (`0.674 ms/obraz`); `RSS = 605.4 MB` (`ΔRSS = +148.3 MB` względem `457.1 MB` bazowego); rozmiar `Pipeline`: `1 783.8 KB` (`1.74 MB`) + `9.83 MB` wag encodera; sprzęt: Apple Silicon MPS + CPU (`12` rdzeni, `18.0 GB` RAM, `macOS arm64`, `Python 3.12.16`, `torch 2.14.1`, `torchvision 0.29.1`, `scikit-learn 1.9.1`).
* Pliki z wynikami w `results/`: `final_test/final_system_metrics.json`, `final_test/final_system_predictions.csv`, `final_test/final_system_confusion_matrix.csv`.
* Commit: tag `task-5` (po wcześniejszym tagu `final-freeze` w commicie `211c6a9`; podział z commita `069140e`, tag `task-1`).
* Wnioski: wynik na `final test` (`0.9241`) jest niemal identyczny z wynikiem `validation` (`0.9245`, `Δ = -0.0004`), co potwierdza brak przeuczenia do zbioru walidacyjnego oraz zasadność wyboru systemu poziomu C. Struktura błędów pozostała stabilna (`59.9%` w klastrze górnej garderoby, `21.7%` `Dress ↔ górna garderoba`, `11.5%` obuwie), a głównym zaobserwowanym ograniczeniem operacyjnym jest nadmierna pewność prawdopodobieństw softmax (`p = 1.000` na części błędów).
