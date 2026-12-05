# Projekt końcowy ZUM 2026/2027

To repozytorium rozwijasz przez cały semestr. Górna część tego pliku mówi, jak pracować. Dolna część to dokumentacja Twojego projektu, którą uzupełniasz w kolejnych zadaniach.

## Jak pracować z tym repozytorium

### Co robisz

Przeprowadzasz jeden wiarygodny eksperyment nadzorowanej klasyfikacji jednolabelowej. Każdy przykład ma dokładnie jedną klasę docelową. Pracujesz na tekście, obrazie, audio albo danych multimodalnych. Projekt jest indywidualny.

Projekt ma trzy poziomy:
1. **Poziom A. Punkt odniesienia.** Prosty, sensowny baseline.
2. **Poziom B. Podejście pretrained.** Co najmniej jedno podejście pretrained. Dobrym pierwszym krokiem jest zamrożony encoder i prosty klasyfikator. Fine tuning nie jest obowiązkowy.
3. **Poziom C. Jedno uzasadnione rozszerzenie.** Odpowiada na to samo pytanie projektu i nie zmienia zmiennej docelowej ani problemu klasyfikacyjnego.

Pełne zasady są w pliku [PROJECT_RULES.md](PROJECT_RULES.md). Przeczytaj je przed zgłoszeniem tematu.

### Od czego zacząć

1. Utwórz własne repozytorium z tego szablonu: wybierz „Use this template”, a następnie „Create a new repository”.
2. Nazwij repozytorium `ZUM_2026_ImięNazwisko`.
3. Repozytorium może być publiczne albo prywatne. Jeśli jest prywatne, dodaj konto prowadzącej wskazane na platformie kursu. Jeśli Twoje dane zawierają informacje osobowe albo wrażliwe, przeczytaj najpierw zasadę o prywatności w [zasadach projektu](PROJECT_RULES.md).
4. Przeczytaj [instrukcję zgłoszenia tematu](assignments/00_topic_submission.md) i zgłoś temat.

### Kolejność i terminy

Wszystkie terminy przypadają w niedzielę o godzinie 23:59. Wszystko oddajesz na platformie kursu.

| Etap | Instrukcja | Termin | Punkty | Co oddajesz |
|---|---|---|---|---|
| Zgłoszenie tematu | [00_topic_submission.md](assignments/00_topic_submission.md) | 18 października 2026 | 0, obowiązkowe | wypełniony szablon zgłoszenia |
| Zadanie 1 | [01_data_and_protocol.md](assignments/01_data_and_protocol.md) | 8 listopada 2026 | 15 | link do repozytorium i tag `task-1` |
| Akceptacja artykułu spoza listy | [scientific_paper_review.md](assignments/scientific_paper_review.md) | 22 listopada 2026 | 0, obowiązkowe dla źródeł spoza listy | pełny opis bibliograficzny oraz DOI albo oficjalny link |
| Zadanie 2 | [02_baseline.md](assignments/02_baseline.md) | 29 listopada 2026 | 15 | link i tag `task-2` |
| Artykuł naukowy | [scientific_paper_review.md](assignments/scientific_paper_review.md) | 6 grudnia 2026 | 10, poza projektem | plik PDF albo Markdown |
| Zadanie 3 | [03_pretrained.md](assignments/03_pretrained.md) | 20 grudnia 2026 | 20 | link i tag `task-3` |
| Zadanie 4 | [04_extension.md](assignments/04_extension.md) | 17 stycznia 2027 | 20 | link i tag `task-4` |
| Zadanie 5 | [05_final_evaluation.md](assignments/05_final_evaluation.md) | 31 stycznia 2027 | 30 | link oraz tagi `final-freeze` i `task-5` |

Projekt jest wart 100 punktów. Artykuł jest osobnym zadaniem za 10 punktów.

### Final test w skrócie

1. Final test wydzielasz w Zadaniu 1 i od razu go zamrażasz.
2. Do końca Zadania 4 nie uruchamiasz na nim żadnego modelu. Wszystkie porównania i wybór systemu robisz na validation.
3. W Zadaniu 5 wybierasz dokładnie jeden finalny system, zapisujesz go w `final_system.md` i tworzysz tag `final-freeze`.
4. Nie trenujesz systemu ponownie na `train + validation` ani na żadnym większym zbiorze.
5. Dopiero potem uruchamiasz final test, jeden raz, tylko dla tego systemu. Wynik testu nie może zmienić systemu.

Szczegóły są w [zasadach projektu](PROJECT_RULES.md), w części „Zasady final test”.

### Tagi Git

Każde oddanie wskazuje commit oznaczony tagiem. Oceniamy stan repozytorium z tego commita.

```bash
git add .
git commit -m "Zadanie 1: protokół i podział danych"
git tag -a task-1 -m "Zadanie 1"
git push origin main
git push origin task-1
```

Polecenie `git ls-remote --tags origin` pokazuje, czy tag jest już na GitHub. Tag możesz też utworzyć na stronie GitHub w zakładce Releases. Nie przesuwaj i nie usuwaj tagów po oddaniu.

### Gdzie co zapisujesz

| Miejsce | Co tam trafia |
|---|---|
| `README.md`, część dolna | dokumentacja projektu |
| `notebooks/` | notebooki kolejnych etapów |
| `src/` | kod wspólny dla notebooków (opcjonalnie) |
| `splits/` | identyfikatory przykładów train, validation i final test ([opis formatu](splits/README.md)) |
| `results/` | metryki i predykcje na validation, dziennik eksperymentów, wynik final test (dopiero po `final-freeze`); [opis układu](results/README.md) |
| `final_system.md` | zapis finalnego systemu (Zadanie 5); [szablon](templates/final_system_template.md) |
| `data/sample/` | mała próbka danych, jeśli licencja i zasady prywatności na to pozwalają |
| `templates/` | szablony do skopiowania |

### Czego nie wrzucasz

* pełnych zbiorów danych;
* dużych wag modeli i checkpointów (przechowujesz je poza repozytorium i opisujesz, gdzie są);
* danych, próbek ani identyfikatorów umożliwiających identyfikację osób;
* haseł, tokenów i kluczy API;
* plików tymczasowych środowiska.

Plik `.gitignore` blokuje typowe przypadki, ale to Ty odpowiadasz za zawartość repozytorium.

### Jak oceniamy

Liczy się poprawność metodologiczna, uzasadnienie decyzji i jakość analizy. Wysokość wyniku nie jest sama w sobie kryterium. Projekt z niższym F1, wykonany poprawnie i dobrze przeanalizowany, może dostać więcej punktów niż projekt z bardzo wysokim wynikiem uzyskanym przy wycieku danych. Kryteria każdego zadania są w jego instrukcji, a rubryka ogólna w [zasadach projektu](PROJECT_RULES.md).

---

# Dokumentacja projektu

## Informacje ogólne

* **Tytuł:** Rozpoznawanie kategorii ubrań - porównanie prostego klasyfikatora z modelem pretrained.
* **Autor:** Piotr Woźnicki.
* **Modalność:** zdjęcia produktów w skali szarości, 28 × 28 pikseli.
* **Problem klasyfikacji:** przypisanie zdjęcia do jednej z 10 kategorii produktów. Każde zdjęcie ma jedną etykietę.

## Problem i pytanie eksperymentalne (Zadanie 1)

1. **Problem:** model dostaje małe zdjęcie produktu ze sklepu internetowego i przypisuje mu jedną z 10 kategorii, np. koszulka, spodnie, sukienka albo but.
2. **Pytanie główne:** Czy cechy z zamrożonego modelu MobileNetV3 Small (wagi ImageNet-1K) z regresją logistyczną pozwolą uzyskać wyższy wynik macro-F1 na zbiorze walidacyjnym niż regresja logistyczna na pikselach?
3. **Pytanie dodatkowe (poziom C):** Czy mała sieć MLP na tych samych zapisanych cechach, uczona na tym samym train i oceniana na tym samym validation, poprawi wynik względem regresji logistycznej?
4. **Dlaczego wynik nie jest przesądzony:** Fashion-MNIST ma bardzo niską rozdzielczość (28 × 28), a MobileNetV3 był uczony na kolorowych zdjęciach ImageNet w rozdzielczości 224 × 224. Powiększenie obrazu i powielenie kanału szarości do trzech kanałów dopasowuje tylko format wejścia i nie dodaje żadnej informacji. Brak poprawy względem baseline również będzie wartościowym wynikiem.

## Dane i licencja (Zadanie 1)

1. **Źródło danych:** zbiór [Fashion-MNIST od Zalando Research](https://github.com/zalandoresearch/fashion-mnist), opisany w pracy Xiao, Rasul, Vollgraf (2017), [arXiv:1708.07747](https://arxiv.org/abs/1708.07747).
2. **Licencja danych:** [MIT](https://github.com/zalandoresearch/fashion-mnist/blob/master/LICENSE), copyright Zalando SE. Pełne dane nie są przechowywane w repozytorium.
3. **Pobranie:** przez `torchvision.datasets.FashionMNIST(root="data/raw", download=True)`. Robi to notebook `notebooks/01_data_and_protocol.ipynb`. Sumy MD5 pobranych plików są zapisane w `splits/split_info.json`.
4. **Wielkość zbioru:** 70 000 obrazów 28 × 28 w skali szarości (wartości 0-255), w tym 60 000 treningowych i 10 000 testowych.
5. **Klasy:** 0 T-shirt/top, 1 Trouser, 2 Pullover, 3 Dress, 4 Coat, 5 Sandal, 6 Shirt, 7 Sneaker, 8 Bag, 9 Ankle boot. Każda klasa ma 6000 obrazów w części treningowej i 1000 w testowej.
6. **Etykiety:** według autorów obrazy to miniatury zdjęć produktów ze sklepu Zalando, a etykieta pochodzi z kodu sylwetki produktu, nadanego ręcznie przez pracowników Zalando. Wykorzystane zostały gotowe etykiety dostarczone ze zbiorem.
7. **Obrazy:** autorzy przycięli zdjęcia, zmniejszyli je do 28 pikseli, wyostrzyli, odwrócili kolory i zamienili na skalę szarości. Produkt jest wycentrowany na czarnym tle.

### Audyt danych

Szczegóły i wykresy są w notebooku `notebooks/01_data_and_protocol.ipynb`.

1. **Braki danych:** nie ma. Wszystkie obrazy mają rozmiar 28 × 28, wartości 0-255 i etykiety 0-9. Nie ma pustych ani jednolitych obrazów.
2. **Statystyki wejścia:** średnia jasność i udział niezerowych pikseli wyraźnie odróżniają buty i torby od ubrań. T-shirt, Pullover, Coat i Shirt są do siebie bardzo podobne.
3. **Duplikaty dokładne:** sprawdzone po hashu SHA-1 każdego obrazu. Nie znaleziono żadnych.
4. **Duplikaty bardzo podobne:** dla każdego obrazu policzono najbliższego sąsiada w całym zbiorze, w odległości RMSE na pikselach przeskalowanych do [0, 1]. Po obejrzeniu par z różnych przedziałów odległości przyjęto próg RMSE ≤ 0.05, ustalony przed jakimkolwiek modelowaniem. Znaleziono 253 pary i 397 obrazów w 171 grupach (największa ma 7 obrazów). 185 par jest wewnątrz train, 7 wewnątrz test, a **61 par łączy train z test**. Żadna para nie ma sprzecznych etykiet.
5. **Wyższy próg:** przy 0.06 obrazy łączą się łańcuchowo w grupy ponad 100 obrazów (głównie różne spodnie), pojawiają się grupy z różnymi klasami, a z train trzeba by usunąć 530 obrazów zamiast 73 (liczone bez transformacji). Wyższy próg łączy więc już różne produkty.
6. **Odbicia lustrzane i przesunięcia:** każdy obraz porównano też po odbiciu w poziomie i po przesunięciu o maksymalnie 2 piksele, z tym samym progiem. Znaleziono 52 pary, z czego 31 nowych (17 odbić i 14 przesunięć o 1 piksel), w tym 16 nowych par między train a test. Są to głównie spodnie, ale też przesunięte kopie sandałów i koszuli. Wszystkie zostały dołączone do grupowania. Łącznie 434 obrazy należą do 182 grup wieloelementowych (największa ma 13 obrazów) i żadna grupa nie ma sprzecznych etykiet.

### Znane ograniczenia danych

1. Bardzo niska rozdzielczość i brak koloru, co jest głównym ograniczeniem dla modelu uczonego na ImageNet.
2. Brak identyfikatora produktu. Poza wykrytymi bliskimi duplikatami nie da się sprawdzić, czy kilka zdjęć przedstawia ten sam produkt.
3. Zdjęcia są ujednolicone (jedno ujęcie z przodu, czarne tło, wycentrowanie). Model nie musi działać na zdjęciach z telefonu ani na zdjęciach osób w ubraniach.
4. Klasy Shirt, T-shirt/top, Pullover i Coat są wizualnie bliskie, a część etykiet może być niejednoznaczna.

## Protokół (Zadanie 1)

1. **Jednostka generalizacji:** nowe zdjęcie produktu w stylu katalogowym Zalando, którego model nie widział ani w tej postaci, ani jako niemal identyczną kopię. Takich danych można się spodziewać w zastosowaniu, np. przy nowych miniaturach produktów w sklepie. Zbiór nie ma identyfikatora produktu, dlatego jednostką jest **grupa bliskich duplikatów**. Obrazy połączone (również pośrednio) parą o RMSE ≤ 0.05, bezpośrednio, po odbiciu w poziomie albo po przesunięciu do 2 pikseli, tworzą jedną grupę. Obraz bez takiej pary jest grupą jednoelementową (`group_id` w plikach podziału).
2. **Podział:**
    * final test to cały oficjalny test (10 000 obrazów) bez zmian, dzięki czemu wynik jest porównywalny z innymi pracami, a test nie został wybrany przeze mnie;
    * 88 obrazów z oficjalnego train, które są w jednej grupie z obrazem testowym, zostało wykluczonych z train i validation (`splits/excluded_ids.csv`), a sam test nie był zmieniany;
    * pozostała część oficjalnego train została podzielona przez `StratifiedGroupKFold(n_splits=6, shuffle=True, random_state=42)`, a pierwszy fold to validation. Grupy nie przechodzą między zbiorami (notebook sprawdza to asercją), a udział każdej klasy w train i validation mieści się w przedziale 9.9-10.0%.
3. **Źródła wycieku danych i zabezpieczenia:**
    * duplikaty i bliskie duplikaty po obu stronach podziału: podział po grupach i usunięcie z train kopii obrazów testowych;
    * preprocessing uczony z danych (np. `StandardScaler` na cechach): dopasowanie tylko na train;
    * augmentacje: nie są planowane, a jeśli się pojawią, to tylko na train i po podziale;
    * wybór modelu i hiperparametrów, w tym decyzja o MLP: tylko na validation;
    * model pretrained: MobileNetV3 był uczony na ImageNet, a nie na Fashion-MNIST, więc nie widział obrazów testowych;
    * zależności czasowe: zbiór nie ma dat, więc nie dotyczy;
    * jedyny kontakt z obrazami testowymi przed Zadaniem 5 to audyt (liczności, hashe, porównanie pikseli z train). Na final test nie był uruchamiany żaden model.
4. **Metryka główna i pomocnicze:** główną miarą jest **macro-F1**, ponieważ każda kategoria jest tak samo ważna, a błędy kumulują się w kilku podobnych klasach (Shirt, T-shirt/top, Pullover, Coat). Klasy są zbalansowane, więc macro-F1 i accuracy będą do siebie zbliżone. Pomocniczo: accuracy, F1 dla każdej klasy, macierz pomyłek oraz koszt (czas i sprzęt).
5. **Seed:** 42 dla podziału (`random_state` w `StratifiedGroupKFold`) i wszystkich kolejnych etapów (numpy, scikit-learn, PyTorch).
6. **Final test:** zamrożony w commicie z tagiem `task-1`, identyfikatory w `splits/`. Jeśli podział będzie później poprawiany, zostanie podany commit poprawionej wersji, a zmiana opisana w dzienniku zmian.

| Zbiór | Liczba przykładów | Liczba niezależnych jednostek (grup) |
|---|---|---|
| train | 49 926 | 49 798 |
| validation | 9 986 | 9 960 |
| final test | 10 000 | 9 990 |
| wykluczone z train (kopie obrazów testowych) | 88 | – |

**Format plików podziału:** kolumny `id`, `group_id`, `label`. `id` ma postać `train_XXXXX` albo `test_XXXXX`, gdzie liczba to indeks w oficjalnym pliku train albo t10k (kolejność z `torchvision`). W `splits/split_info.json` zapisano regułę duplikatów, seed, liczności i sumy MD5 danych.

**Stabilność estymaty:** validation i final test mają po około 10 000 niezależnych jednostek, więc 95% przedział ufności dla accuracy rzędu 0.85-0.90 wynosi około ±0.6-0.7 p.p. Mniej stabilne będzie F1 pojedynczych klas (około 1000 jednostek na klasę, przy F1 ≈ 0.7 około ±3 p.p.), więc różnice między modelami w jednej klasie rzędu 1-2 p.p. nie będą rozstrzygające.

## Wyniki (Zadania 2 do 5)

Wyniki na validation:

| Podejście | Zadanie | Metryka główna | Metryki pomocnicze | Czas i sprzęt | Uwagi |
|---|---|---|---|---|---|
| Trivial baseline | 2 | `macro-F1 = 0.0182` | `accuracy = 0.1001` (`stratified`: `macro-F1 = 0.1032`, `acc = 0.1032`) | `fit 0.18 s`, `val 0.03 s`, `ΔRSS 154 MB` (`959 MB` proc. z `torch`), CPU (i9-14900K, bez GPU) | `DummyClassifier(most_frequent)` w `Pipeline`; 9 klas ma `F1 = 0` |
| Baseline | 2 | `macro-F1 = 0.8527` | `accuracy = 0.8534` (F1 klas: od `0.6103` `Shirt` do `0.9708` `Trouser`) | `fit 10.23 s` (siatka 4× `C`: `112.5 s`), `val 0.04 s`, `ΔRSS 217 MB` (`1022 MB` proc., `31.9 KB` model), CPU (i9-14900K, bez GPU) | `Pipeline`: piksele `/ 255.0` → `LogisticRegression(C=0.1, lbfgs)`; `final test` nieużywany |
| Podejście pretrained | 3 | `macro-F1 = 0.9151` | `accuracy = 0.9155` (F1 klas: od `0.7650` `Shirt` do `0.9870` `Bag`; `+0.0624` vs baseline) | `ekstrakcja 31.20 s` (`train`) + `6.24 s` (`val`, MPS), `fit 2.31 s` (siatka 4× `C`: `15.09 s`), `val pred 0.0052 s`, `ΔRSS 343 MB` (`917 MB` proc., `37.4 KB` `Pipeline` + `9.83 MB` wagi encodera), Apple Silicon MPS + CPU (`12` rdzeni, `18 GB` RAM) | Zamrożony `MobileNetV3 Small` (`IMAGENET1K_V1`, 576 cech) → `StandardScaler` → `LogisticRegression(C=0.1, lbfgs)`; `final test` nieużywany |
| Rozszerzenie | 4 | `macro-F1 = 0.9245` | `accuracy = 0.9247` (F1 klas: od `0.7870` `Shirt` do `0.9904` `Trouser`; `+0.0094` vs Zad. 3, `+0.0718` vs baseline) | `fit 8.52 s` (siatka 4× MLP: `20.32 s`, na zapisanych cechach z Zad. 3), `val pred 0.0082 s`, `ΔRSS 384 MB` (`1199 MB` proc., `1.74 MB` `Pipeline` + `9.83 MB` wagi encodera), CPU (`macOS arm64`, `12` rdzeni, `18 GB` RAM) | Zamrożony `MobileNetV3 Small` (576 cech) → `StandardScaler` → `MLP(256, ReLU, alpha=0.01, early_stopping)`; hipoteza potwierdzona (`0.9245 ≥ 0.9221`, błędy górnej garderoby `467 < 538`); `final test` nieużywany |

### Zadanie 2 — baseline (poziom A)

Szczegóły, wykresy i pełne tabele znajdują się w [notebooks/02_baseline.ipynb](notebooks/02_baseline.ipynb) oraz w [results/experiment_log.md](results/experiment_log.md).

1. **Pipeline i uzasadnienie preprocessingu:** wszystkie modele działają wyłącznie na danych z `train` (`49 926` obrazów) i `validation` (`9 986` obrazów) wczytanych przez `load_train_val()` z [src/fmnist.py](src/fmnist.py) — plik testowy i `splits/test_ids.csv` nie są otwierane. Wewnątrz `sklearn.pipeline.Pipeline` obrazy 28 × 28 są spłaszczane do 784 cech i dzielone przez `255.0` (`flatten_and_scale`). Świadomie pominięto `StandardScaler`: wszystkie piksele są już w tej samej skali `[0, 1]`, a na samym `train` 11/784 pikseli brzegowych ma `std < 0.01` (49/784 ma `std < 0.05`), więc dzielenie przez odchylenie standardowe wzmacniałoby szum czarnego tła. Pominięto też PCA i augmentacje, aby zachować czysty, interpretowalny baseline dla porównania z Zadaniem 3.
2. **Wybór hiperparametru `C`:** dla `LogisticRegression(solver="lbfgs", max_iter=1000, random_state=42)` sprawdzono siatkę `C ∈ {0.01, 0.1, 1.0, 10.0}`. Wszystkie modele zbiegły bez ostrzeżeń (`n_iter` od 185 do 940); `train macro-F1` rośnie monotonicznie (`0.8570 → 0.8868`), a optimum na `validation` osiągnięto dla `C = 0.1` (`macro-F1 = 0.8527`, `accuracy = 0.8534`; powyżej `0.1` wynik spada do `0.8439` przy `C = 10.0`). Wytrenowany `Pipeline` zapisano w [results/validation/baseline_logreg.joblib](results/validation/baseline_logreg.joblib) (`31.9 KB`), a metryki i predykcje w [results/validation/](results/validation/). Całkowity `RSS` procesu (~`959–1022 MB`) obejmuje bazowe ~`805 MB` po załadowaniu `torch`/`torchvision` w `src/fmnist.py`; faktyczny przyrost dla `LogisticRegression` ponad `DummyClassifier` to ok. `64 MB` (`ΔRSS = 217 MB` vs `154 MB`).
3. **Macierz pomyłek i analiza 5 błędów:** na `validation` popełniono `1 464` błędy (`14.66%`). Klasy o wyraźnej sylwetce mają wysokie F1 (`Trouser` `0.9708`, `Bag` `0.9518`, `Ankle boot` `0.9388`, `Sandal` `0.9274`, `Sneaker` `0.9262`), natomiast **`906` (`61.9%`)** błędów skupia się między czterema klasami górnej garderoby (`Shirt → T-shirt/top`: `161`, `Pullover → Coat`: `130`, `Shirt → Pullover`: `114`, `Shirt → Coat`: `103`, `Coat → Pullover`: `99`), a **`194` (`13.3%`)** w klastrze obuwia (`Sandal → Sneaker`: `45`, `Ankle boot → Sneaker`: `42`). Analiza 5 konkretnych błędów z obu klastrów (`train_54980`, `train_49500`, `train_15570`, `train_59990`, `train_52717`) wskazuje jako główne hipotezy przyczyn: (a) silne uzależnienie liniowych wag `Shirt` od obecności długich rękawów (`train_54980` mylony z `T-shirt/top`, `p=0.99`), (b) maskowanie detali kroju przez kontrastowy wzór lub nadruk (`train_15570`, `train_49500`), (c) nakładanie się sylwetki krótszych okryć wierzchnich i swetrów (`train_59990`), oraz (d) płaską podeszwę sandałów bez obcasa przypominającą w 28 × 28 profil sneakersów (`train_52717`, `p=0.99`).

### Zadanie 3 — podejście pretrained (poziom B)

Szczegóły, wykresy i pełne tabele znajdują się w [notebooks/03_pretrained.ipynb](notebooks/03_pretrained.ipynb) oraz w [results/experiment_log.md](results/experiment_log.md).

1. **Opis modelu pretrained (`MobileNetV3 Small`, `IMAGENET1K_V1`):** na podstawie dokumentacji/metadanych `torchvision.models.MobileNet_V3_Small_Weights.IMAGENET1K_V1` oraz publikacji architektury Howard et al. (2019), *Searching for MobileNetV3* (ICCV 2019):
   * **Cel pretrainingu:** nadzorowana klasyfikacja wieloklasowa na 1000 klas obiektów (minimalizacja entropii krzyżowej, standardowa receptura klasyfikacyjna `torchvision`).
   * **Dane pretrainingowe:** ImageNet-1K (ILSVRC 2012), ok. 1,28 mln kolorowych zdjęć naturalnych w 1000 kategoriach (`acc@1 = 67.668%`, `acc@5 = 87.402%` na walidacji ImageNet-1K wg `weights.meta`). Metadane `weights.meta` podają link do ogólnej receptury treningowej w `pytorch/vision`, ale nie zawierają osobnej karty danych z audytem filtrowania ani pełnej listy hiperparametrów tego konkretnego checkpointu.
   * **Architektura encodera:** lekka sieć konwolucyjna MobileNetV3-Small zaprojektowana z użyciem Neural Architecture Search i NetAdapt, oparta na odwróconych blokach rezydualnych (inverted residual) z konwolucjami depthwise separable, modułach Squeeze-and-Excitation (SE) oraz aktywacjach ReLU i Hardswish (`0.057` GFLOPs przy `224 × 224`, plik wag `9.83 MB`).
   * **Sposób uzyskania reprezentacji:** każdy obraz `28 × 28` (skala szarości) jest przeskalowywany do `[0, 1]`, powiększany dwuliniowo (`bilinear`) bezpośrednio do `224 × 224` (świadomie bez `Resize(256) + CenterCrop(224)`, aby nie ucinać krawędzi wycentrowanych produktów takich jak wysokie buty lub torby), powielany do 3 kanałów RGB i normalizowany statystykami ImageNet (`mean=[0.485, 0.456, 0.406]`, `std=[0.229, 0.224, 0.225]`). Obraz przechodzi przez `model.features` i `model.avgpool` (`AdaptiveAvgPool2d(1)`), co po spłaszczeniu daje **576-wymiarowy wektor cech (`float32`)**; głowica ImageNet (`classifier`: `576 → 1024 → 1000` z `Dropout(0.2)`) jest pomijana.
   * **Licencja wag i ograniczenia wejścia:** kod i wagi `torchvision` udostępniane są na licencji **BSD-3-Clause** (`pytorch/vision`), a sam zbiór ImageNet podlega osobnym warunkom dostępu badawczego/niekomercyjnego. Dzięki `AdaptiveAvgPool2d(1)` model nie ma sztywnego górnego limitu rozdzielczości (`min_size=(1, 1)` w `weights.meta`), jednak był uczony na 3-kanałowych kolorowych zdjęciach `224 × 224`, więc powiększenie szarych miniatur `28 × 28` dopasowuje wyłącznie format wejścia i nie dodaje nowej informacji.
   * **Parametry zamrożone vs trenowane:** cały encoder `model.features` (**927 008** parametrów, w tym statystyki BatchNorm w trybie `eval()`) pozostaje zamrożony (`requires_grad=False`), a głowica ImageNet (**1 615 848** parametrów) nie jest używana. Trenowane wyłącznie na `train` są tylko parametry `Pipeline`: `StandardScaler` (`576 × 2 = 1 152` parametry) oraz wieloklasowa `LogisticRegression` (`576 × 10 + 10 = 5 770` parametrów), łącznie **6 922** parametry.
2. **Uczciwe porównanie z baseline i wybór `C`:** użyto identycznego podziału (`train` `49 926`, `validation` `9 986`, bez `final test`), tej samej metryki (`macro-F1`), tego samego seeda (`42`) oraz tej samej rodziny klasyfikatora (`LogisticRegression(solver="lbfgs", max_iter=1000, random_state=42)`) i siatki `C ∈ {0.01, 0.1, 1.0, 10.0}`. W przeciwieństwie do surowych pikseli `[0, 1]` z Zadania 2 aktywacje MobileNetV3 mają silnie zróżnicowaną skalę między kanałami (`std` na `train` od `0.0194` do `0.8587`, iloraz `44.3×`, brak kanałów stałych), co uzasadnia włączenie `StandardScaler` wewnątrz `Pipeline`. Wszystkie 4 modele zbiegły bez ostrzeżeń (`n_iter` od `168` do `463`), a optimum na `validation` osiągnięto dla `C = 0.1`: **`macro-F1 = 0.9151`** (`accuracy = 0.9155`, `train macro-F1 = 0.9426`), czyli **+0.0624** (+6,24 p.p.) ponad baseline z Zadania 2 (`0.8527`).
3. **Koszt obliczeniowy:** jednorazowa ekstrakcja cech na Apple Silicon MPS zajęła `31.20 s` dla `train` i `6.24 s` dla `validation` (wyższy koszt niż bezstanowe spłaszczenie pikseli z Zadania 2 oraz `9.83 MB` wag encodera), natomiast dopasowanie `Pipeline` dla `C=0.1` na 576 cechach trwało zaledwie `2.31 s` (`15.09 s` dla całej siatki 4 wartości `C`, predykcja na `validation` z gotowych cech `0.0052 s`, rozmiar `Pipeline` `37.4 KB`, `RSS = 916.8 MB`, `ΔRSS = 343.2 MB`). Zapisane cechy `train`/`validation` znajdują się lokalnie w `data/features/mobilenet_v3_small_train_val.npz` (poza git) do wykorzystania w Zadaniu 4.
4. **Porównanie błędów (gdzie pretrained pomaga, a gdzie nie):** poprawa wystąpiła we wszystkich 10 klasach, a liczba błędów na `validation` spadła z `1 464` (`14.66%`) do `844` (`8.45%`) — model naprawił **941** błędów baseline przy **321** regresjach (bilans netto `+620`, `523` błędy wspólne). Największe zyski przypadły na najsłabsze klasy z Zadania 2: `Shirt` (`0.6103 → 0.7650`, `+0.1547`), `Pullover` (`0.7436 → 0.8703`, `+0.1266`), `Coat` (`0.7632 → 0.8576`, `+0.0944`), `T-shirt/top` (`0.8137 → 0.8696`, `+0.0559`) i `Sandal` (`0.9274 → 0.9780`, `+0.0506`). Spośród 5 błędów analizowanych w Zadaniu 2 naprawione zostały 3 (`train_49500`, `train_15570`, `train_52717` — cechy konwolucyjne lepiej radzą sobie z nadrukami, wzorami i lokalnymi krawędziami), natomiast nadal błędne pozostają `train_54980` (`Shirt → T-shirt/top`) i `train_59990` (`Coat → Pullover`), gdzie powiększenie `28 × 28` nie odtwarza brakujących detali kroju. Klaster górnej garderoby odpowiada wciąż za `538 / 844` (`63.7%`) błędów, a wśród pewnych siebie regresji pojawiają się nietypowe wycięcia butów mylone z sandałami (`Ankle boot → Sandal`, np. `train_57962`, `train_48863`).

### Zadanie 4 — rozszerzenie (poziom C)

#### Plan, hipoteza i kryterium oceny (zapis przed eksperymentem)

1. **Wybór rozszerzenia i uzasadnienie na podstawie Zadania 3:** zgodnie z pytaniem dodatkowym (poziom C) z Zadania 1 sprawdzamy nieliniową głowicę klasyfikacyjną — małą jednowarstwową sieć **MLP (`MLPClassifier` z aktywacją `ReLU` i regularyzacją L2)** uczoną na **dokładnie tych samych 576 zapisanych cechach** z zamrożonego `MobileNetV3 Small` (`IMAGENET1K_V1`). W Zadaniu 3 regresja logistyczna na tych cechach poprawiła `validation macro-F1` z `0.8527` do `0.9151`, ale nadal `538 / 844` (`63.7%`) błędów skupia się w klastrze czterech klas górnej garderoby (`Shirt` `F1 = 0.7650`, `Coat` `0.8576`, `T-shirt/top` `0.8696`, `Pullover` `0.8703`). Rozszerzenie nie zmienia zmiennej docelowej ani problemu (nadal 10-klasowa klasyfikacja jednolabelowa Fashion-MNIST).
2. **Hipoteza:** zastąpienie klasyfikatora liniowego małą nieliniową siecią MLP z regularyzacją L2 na tych samych 576 cechach z `MobileNetV3 Small` poprawi `macro-F1` na `validation`, przede wszystkim przez zmniejszenie liczby pomyłek w klastrze górnej garderoby (`Shirt`, `T-shirt/top`, `Pullover`, `Coat`).
3. **Kryterium sukcesu:** rozszerzenie uznamy za pomocne, jeśli najlepsza konfiguracja z ustalonej siatki 4 modeli MLP (`hidden_layer_sizes ∈ {(128,), (256,)}`, `alpha ∈ {0.01, 0.1}`, ten sam budżet 4 konfiguracji co w Zadaniach 2 i 3; `Adam`, `batch_size=256`, `max_iter=100`, `early_stopping=True` z wewnętrznym `validation_fraction=0.1` wyłącznie w obrębie `train`, `n_iter_no_change=10`, `random_state=42`, poprzedzone `StandardScaler` w `Pipeline`) osiągnie na `validation` **`macro-F1 ≥ 0.9221`** (poprawa o co najmniej **+0.0070** / +0.70 p.p. ponad `0.9151` z Zadania 3 — próg odpowiadający 95% przedziałowi ufności `±0.6–0.7 p.p.` oszacowanemu w Zadaniu 1) oraz zmniejszy liczbę błędów w klastrze górnej garderoby (`< 538`). Mniejsza poprawa lub jej brak będzie równorzędnym wynikiem wskazującym, że głównym ograniczeniem jest sama reprezentacja z zamrożonego encodera na miniaturach `28 × 28`, a nie liniowość klasyfikatora.
4. **Protokół:** identyczne `train` (`49 926`) i `validation` (`9 986`), ta sama metryka (`macro-F1`), ten sam `seed = 42`, `final test` pozostaje nieużywany.

#### Wyniki, porównanie i interpretacja

Szczegóły, wykresy i pełne tabele znajdują się w [notebooks/04_extension.ipynb](notebooks/04_extension.ipynb) oraz w [results/experiment_log.md](results/experiment_log.md).

1. **Wyniki pre-rejestrowanej siatki 4 konfiguracji MLP (na zapisanych 576 cechach z Zadania 3):** wszystkie 4 konfiguracje zbiegły przez wewnętrzny `early_stopping` (`19–41` epok, bez ostrzeżeń). Optimum na `validation` osiągnęła konfiguracja **`hidden_layer_sizes=(256,)`, `alpha=0.01`**: **`macro-F1 = 0.9245`** (`accuracy = 0.9247`, `train macro-F1 = 0.9936`, `41` epok, `467` błędów w klastrze górnej garderoby). Pozostałe konfiguracje: `(128,), alpha=0.01 → 0.9165`, `(128,), alpha=0.1 → 0.9193`, `(256,), alpha=0.1 → 0.9187`.
2. **Porównanie na `validation` (poziomy A, B i C) oraz koszt:**
   * **Jakość:** `Baseline (A)` `0.8527` → `MobileNetV3 + LogReg (B)` `0.9151` (`+0.0624`) → **`MobileNetV3 + MLP (C)` `0.9245`** (`+0.0094` vs B, `+0.0718` vs A). Liczba błędów na `validation` spadła z `1 464` (A) i `844` (B) do **`752`** (`7.53%`, C) — względem Zadania 3 naprawiono `311` przykładów przy `219` regresjach (bilans netto `+92`).
   * **Klaster górnej garderoby:** błędy spadły z `538` (Zadanie 3) do **`467`** (`-71` błędów, `-13.2%`), a największe przyrosty F1 wobec regresji logistycznej wystąpiły dokładnie w tym klastrze: `Coat` (`0.8576 → 0.8892`, `+0.0317`), `Pullover` (`0.8703 → 0.8941`, `+0.0238`) i `Shirt` (`0.7650 → 0.7870`, `+0.0220`). W klasach obuwia wynik praktycznie się nie zmienił (`Sneaker` `-0.0004`, `Ankle boot` `-0.0017`).
   * **Koszt:** wielokrotnie wykorzystano gotowe cechy z Zadania 3 (ten sam koszt ekstrakcji `31.20 s` `train` + `6.24 s` `validation` na MPS); trening wybranego MLP na CPU zajął `8.52 s` (cała siatka 4 konfiguracji: `20.32 s`, predykcja na `validation`: `0.0082 s`, `RSS = 1199.4 MB`, `ΔRSS = 383.7 MB`, `fit_peak_alloc = 247.0 MB`). Rozmiar zapisanego `Pipeline` wzrósł z `37.4 KB` (B) do `1 783.8 KB` (`1.74 MB`, `150 282` trenowanych parametrów MLP + `1 152` `StandardScaler` przy tych samych `927 008` zamrożonych parametrach encodera).
3. **Czy hipoteza się potwierdziła?** **Tak** — oba pre-rejestrowane w commicie `a064451` kryteria zostały spełnione (`val macro-F1 = 0.9245 ≥ 0.9221` oraz błędy w klastrze górnej garderoby `467 < 538`). Nieliniowa warstwa ukryta na tych samych cechach `MobileNetV3 Small` pozwoliła lepiej rozdzielić nakładające się klasy górnej garderoby niż granica liniowa.
4. **Czego ten wynik nie dowodzi:**
   * Wynik `0.9245` jest estymatą deweloperską po wyborze najlepszej z 4 konfiguracji na `validation` — niezależną ocenę generalizacji da dopiero jednorazowy `final test` w Zadaniu 5 po `final-freeze`.
   * Przewaga `+0.0094` nad regresją logistyczną jest umiarkowana (niewiele ponad szerokość 95% przedziału ufności `±0.6–0.7 p.p.`), a duża luka `train = 0.9936` vs `val = 0.9245` wskazuje na wyraźne przeuczenie MLP mimo `alpha=0.01` i early stoppingu.
   * Eksperyment dotyczy jednego seeda (`42`) i zamrożonych cech — nie dowodzi stabilności przewagi na wszystkich seedach ani przewagi nad fine-tuningiem całego encodera, a `467 / 752` (`62.1%`) błędów nadal pozostaje w klastrze górnej garderoby (w tym nierozwiązane `train_54980` i `train_59990`), co odzwierciedla ograniczenie samych miniatur `28 × 28`.
   * Wewnętrzny `early_stopping` w `MLPClassifier` (`validation_fraction=0.1`) dzieli `train` losowo po przykładach, a nie po `group_id` (w obrębie `train` znajduje się 128 kopii bliskich duplikatów na 49 926 obrazów, czyli `0.25%`); nie wpływa to na niezależność zewnętrznego `validation` ani `final test`, ale może minimalnie opóźniać moment zatrzymania w obrębie `train`.

Wynik na final test, wyłącznie dla finalnego systemu i dopiero po utworzeniu tagu `final-freeze`:

| System | Metryka główna | Metryki pomocnicze |
|---|---|---|
| `extension_mobilenetv3_mlp` (zamrożony `MobileNetV3 Small` + `StandardScaler` + `MLP(256, ReLU, alpha=0.01)`) | **`macro-F1 = 0.9241`** (`0.924055`; `Δ = -0.0004` vs `validation`) | `accuracy = 0.9241` (`759` błędów / `10 000`), F1 klas: od `0.7754` (`Shirt`) do `0.9875` (`Bag`); inferencja `6.74 s` (`0.674 ms/obraz`, MPS + CPU), `RSS = 605.4 MB` |

## Finalny system (Zadanie 5)

Pełny zapis zamrożonego systemu znajduje się w [final_system.md](final_system.md) (commit `211c6a9`, tag `final-freeze`), a jednorazowa ewaluacja końcowa w [notebooks/05_final_evaluation.ipynb](notebooks/05_final_evaluation.ipynb) oraz [results/final_test/](results/final_test/).

1. **Wybór finalnego systemu i uzasadnienie (wyłącznie na podstawie `validation`):** spośród czterech ocenionych podejść (`Dummy`: `0.0182`, poziom A `baseline_logreg`: `0.8527`, poziom B `pretrained_mobilenetv3_logreg`: `0.9151`, poziom C `extension_mobilenetv3_mlp`: `0.9245`) wybrano poziom C (`results/validation/extension_mobilenetv3_mlp.joblib`, SHA-256 `64800bc657a1d107f6054e6d36538cfab0c410511af3208d5d3f1be30820c73f`), bez ponownego trenowania na `train + validation`. System osiągnął najwyższe `macro-F1` (`+0.0094` ponad B i `+0.0718` ponad A), spełnił oba pre-rejestrowane kryteria Zadania 4 (`≥ 0.9221` i redukcja błędów w klastrze górnej garderoby z `538` do `467`) przy zachowaniu lekkiego, zamrożonego encodera (`0.057` GFLOPs) i bardzo niskiego kosztu inferencji.
2. **Porównanie `final test` z `validation`:** po utworzeniu tagu `final-freeze` uruchomiono `final test` dokładnie jeden raz (`10 000` obrazów, `9 990` grup), uzyskując **`macro-F1 = 0.9241`** (`accuracy = 0.9241`). Różnica względem `validation` (`0.9245`) wynosi jedynie **`-0.0004` (`-0.04 p.p.`)**, mieszcząc się głęboko w 95% przedziale ufności (`±0.6–0.7 p.p.`). Wynik na `final test` w pełni potwierdza zasadność wyboru poziomu C oraz brak istotnego przeuczenia do zbioru walidacyjnego.
3. **Analiza błędów i przykładów sukcesów (`validation` i `final test`, bez zmian systemu):** rozkład błędów na `final test` (`759` błędów = `7.59%`) niemal dokładnie powtarza wzorzec z `validation` (`752` błędy = `7.53%`):
   * **Klaster górnej garderoby (`Shirt`, `T-shirt/top`, `Pullover`, `Coat`):** `455 / 759` (`59.9%` vs `62.1%` na `validation`; najczęstsze pary: `Shirt → T-shirt/top` `86`, `T-shirt/top → Shirt` `79`, `Shirt → Coat` `61`, `Pullover → Shirt` `54`, `Shirt → Pullover` `45`, `Coat → Shirt` `41`).
   * **`Dress` ↔ górna garderoba:** `165 / 759` (`21.7%`, m.in. `Dress → Shirt` `40`).
   * **Klaster obuwia (`Sandal`, `Sneaker`, `Ankle boot`):** `87 / 759` (`11.5%` vs `11.4%` na `validation`; m.in. `Ankle boot → Sneaker` `35`).
   * **Pozostałe:** `52 / 759` (`6.9%`).
   * **Przykłady i hipotezy:** system pewnie rozpoznaje typowe sylwetki i krawędzie także w trudniejszych klasach (`test_00007` `Shirt`, `test_00079` `Coat`, `test_00001` `Pullover`, `test_00008` `Sandal` — wszystkie `p = 1.000`), natomiast wśród pewnych siebie błędów (`test_07130` `Shirt → Coat`, `test_00147` `Shirt → Dress`, `test_01194` `Pullover → Shirt`, `test_03531` `T-shirt/top → Dress`, wszystkie `p_pred = 1.000`) główne hipotezy to nakładanie się sylwetki dłuższych górnych ubrań z sukienkami/płaszczami w `28 × 28` oraz silna nadmierna pewność (overconfidence) prawdopodobieństw softmax MLP.
4. **Koszt systemu:** pełna inferencja na `10 000` obrazach testowych trwała `6.74 s` (`6.71 s` ekstrakcji na MPS + `0.0253 s` predykcji MLP na CPU, tj. `0.674 ms/obraz`), `RSS = 605.4 MB` (`ΔRSS = +148.3 MB`), rozmiar artefaktów: `1.74 MB` (`Pipeline`) + `9.83 MB` (wagi `MobileNetV3 Small`).
5. **Czego wynik nie dowodzi:** `macro-F1 = 0.9241` dotyczy wyłącznie ujednoliconych miniatur katalogowych `28 × 28` w skali szarości z jednego sklepu (Zalando) i nie dowodzi generalizacji na zdjęcia z telefonu, zdjęcia na osobach, kolorowe tła ani inne sklepy; nie dowodzi też przewagi nad pełnym fine-tuningiem encodera ani pełnej niezależności od seeda (`42`), a jednostką generalizacji pozostaje zdjęcie/grupa bliskich duplikatów (brak ID produktu).
6. **Kwestie etyczne i ryzyka użycia:** zbiór Fashion-MNIST nie zawiera danych osobowych ani wizerunków ludzi, więc nie wiąże się z ryzykiem naruszenia prywatności. W realnym zastosowaniu e-commerce istotnymi ryzykami są jednak: `~7.6%` błędnej kategoryzacji (w tym `~22.5%` błędów dla `Shirt`), brak kalibracji softmax (`p = 1.000` przy części błędów utrudnia automatyczne wyłapywanie niepewnych przypadków) oraz potencjalnie gorsza jakość dla fasonów i strojów spoza europejskiego katalogu Zalando z 2017 r. Przed ewentualnym użyciem produkcyjnym konieczna byłaby kalibracja prawdopodobieństw (np. temperature scaling) i mechanizm weryfikacji przez człowieka.

## Reprodukcja

1. **Środowisko:** Python 3.13.17 w wirtualnym środowisku `.venv`. Biblioteki są w `requirements.txt` (`pip install -r requirements.txt`, dla Zadania 2 dopisano jawnie używane `joblib==1.6.0` i `psutil==7.2.2`). Wersja torch z obsługą GPU: `pip install torch==2.14.1 torchvision==0.29.1 --index-url https://download.pytorch.org/whl/cu126`.
2. **Dane:** pobierane automatycznie do `data/raw/`, który jest w `.gitignore`.
3. **Próbka:** `data/sample/` zawiera 20 obrazów z train (po 2 z każdej klasy) i plik `labels.csv`. Tworzy je ostatnia komórka notebooka.
4. **Kolejność uruchamiania:** oba notebooki uruchamiane są z katalogu `notebooks/` (wspólny kod jest w `src/fmnist.py`):
    * Zadanie 1: `notebooks/01_data_and_protocol.ipynb` (audyt i utworzenie `splits/`);
    * Zadanie 2: `notebooks/02_baseline.ipynb` (wczytuje wyłącznie `train` i `validation` ze `splits/`, bez `final test`, zapisuje wyniki do `results/validation/`);
    * Zadanie 3: `notebooks/03_pretrained.ipynb` (wczytuje wyłącznie `train` i `validation` ze `splits/`, ekstrahuje 576-wymiarowe cechy z `MobileNetV3 Small` do lokalnego `data/features/`, dopasowuje `StandardScaler + LogisticRegression`, zapisuje wyniki do `results/validation/`);
    * Zadanie 4: `notebooks/04_extension.ipynb` (wczytuje zapisane cechy z `data/features/mobilenet_v3_small_train_val.npz`, weryfikuje identyfikatory ze `splits/`, uruchamia pre-rejestrowaną siatkę 4 konfiguracji `StandardScaler + MLPClassifier`, zapisuje wyniki do `results/validation/`);
    * Zadanie 5: `notebooks/05_final_evaluation.ipynb` (weryfikuje SHA-256 zamrożonego `results/validation/extension_mobilenetv3_mlp.joblib` z `final_system.md`, wczytuje `t10k` i `splits/test_ids.csv` po sprawdzeniu MD5, uruchamia jednorazową inferencję i zapisuje wyniki do `results/final_test/`).
5. **Sprzęt i czas:**
    * Zadanie 1: odległości między obrazami liczone są na karcie RTX 4080 SUPER, co zajmuje około minuty (na CPU kilka minut);
    * Zadanie 2: całość liczona wyłącznie na CPU (`Intel Core i9-14900K`, `63.7 GB` RAM, bez GPU); trening wybranego `LogisticRegression` (`C=0.1`) trwa ok. `10.2 s` (cała siatka 4 wartości `C` ok. `112.5 s`, `DummyClassifier` `< 0.2 s`);
    * Zadanie 3: ekstrakcja cech `MobileNetV3 Small` liczona na Apple Silicon MPS (`macOS arm64`, `12` rdzeni, `18.0 GB` RAM, `Python 3.12.16`, `torch 2.14.1`, `torchvision 0.29.1`) zajmuje `31.2 s` (`train`) + `6.2 s` (`validation`), a dopasowanie `StandardScaler + LogisticRegression` (`C=0.1`) na CPU trwa `2.3 s` (cała siatka 4 wartości `C`: `15.1 s`);
    * Zadanie 4: trening wybranego `StandardScaler + MLPClassifier(256, alpha=0.01)` na CPU (`macOS arm64`, `12` rdzeni, `18.0 GB` RAM) trwa `8.5 s` (cała siatka 4 konfiguracji: `20.3 s`) na zapisanych cechach z Zadania 3;
    * Zadanie 5: jednorazowa ewaluacja `final test` (`10 000` obrazów) na Apple Silicon MPS + CPU trwa `6.74 s` (`6.71 s` ekstrakcji + `0.025 s` predykcji MLP, `0.674 ms/obraz`).
6. **Wersja podziału:** wiążące są pliki podziału zapisane w repozytorium. Na innym sprzęcie odległości liczone w float32 mogą minimalnie różnić się na granicy progu, a inna wersja scikit-learn może inaczej przydzielić grupy do validation. Dlatego kolejne etapy wczytują identyfikatory z `splits/` i nie tworzą podziału od nowa.

## Ograniczenia

1. Jednostką generalizacji jest zdjęcie, a nie produkt, ponieważ zbiór nie ma identyfikatora produktu. Wykrywanie bliskich duplikatów (również po odbiciu i przesunięciu do 2 pikseli) nie wychwyci tego samego produktu sfotografowanego inaczej, obróconego, przeskalowanego albo przesuniętego o więcej pikseli. Wynik nie pozwala więc na pewne wnioski o nowych modelach ubrań.
2. Próg RMSE ≤ 0.05 został ustalony na podstawie oglądania par, a nie gotowej reguły. Między 0.05 a 0.07 nadal pojedynczo trafiają się pary wyglądające na ten sam produkt, więc niewielka część takich par może znaleźć się po obu stronach podziału. Wyższy próg tego nie rozwiązuje, bo łączy też wiele różnych produktów.
3. Niska rozdzielczość (28 × 28) i skala szarości wyraźnie różnią się od danych ImageNet. Powiększenie obrazu nie dodaje informacji, więc wynik modelu pretrained dotyczy tego konkretnego przeniesienia między domenami, a nie MobileNetV3 w ogóle.
4. Wszystkie obrazy pochodzą z jednego sklepu i mają jeden styl zdjęć, więc wyników nie można automatycznie przenieść na inne zdjęcia ubrań.
5. Model liniowy na surowych pikselach (`LogisticRegression`) nie jest odporny na różnice długości rękawów, kroju, kołnierzyka ani kontrastowych wzorów na ubraniach, co powoduje silne nakładanie się klas `Shirt`, `T-shirt/top`, `Pullover` i `Coat`.
6. Wyniki `macro-F1 = 0.8527` (Zadanie 2), `0.9151` (Zadanie 3) oraz `0.9245` (Zadanie 4) na `validation` po wyborze konfiguracji na tym samym zbiorze są estymatami deweloperskimi, a nie niezależną oceną końcową.
7. Porównanie czasów obliczeń między Zadaniem 2 (CPU Intel Core i9-14900K, Windows) a Zadaniami 3–5 (Apple Silicon MPS + CPU, macOS) odbywało się na różnym sprzęcie, dlatego czasy są orientacyjne dla danego stanowiska.
8. Prawdopodobieństwa softmax finalnej sieci MLP wykazują silną nadmierną pewność (overconfidence, np. `p = 1.000` na błędnych predykcjach), więc nie nadają się bezpośrednio do progowania niepewności bez dodatkowej kalibracji.

## Dziennik zmian

| Data | Zadanie | Co zmieniono i dlaczego |
|---|---|---|
| 2026-11-08 | 1 | Audyt danych, grupowanie bliskich duplikatów (RMSE ≤ 0.05, również po odbiciu i przesunięciu), usunięcie z train 88 kopii obrazów testowych, podział train / validation (StratifiedGroupKFold, seed 42), zamrożenie oficjalnego testu jako final test. |
| 2026-11-28 | 2 | Trivial baseline (`DummyClassifier` `most_frequent` oraz kontrolnie `stratified`) i baseline poziomu A (piksele `[0, 1]` + `LogisticRegression` w `Pipeline`, dobór `C` na `validation`, macierz pomyłek, analiza 5 błędów, zapis wyników i modelu `.joblib` w `results/validation/`, dziennik eksperymentów). `Final test` nieużywany. |
| 2026-12-05 | 3 | Podejście pretrained poziomu B (zamrożony `MobileNetV3 Small` `IMAGENET1K_V1` → 576 cech + `StandardScaler` + `LogisticRegression` `C=0.1` w `Pipeline`, `validation macro-F1 = 0.9151`, porównanie z baseline, koszt i analiza błędów naprawionych oraz regresji, zapis wyników w `results/validation/` i lokalnego cache cech w `data/features/`). `Final test` nieużywany. |
| 2026-12-05 | 4 | Pre-rejestracja hipotezy i kryterium sukcesu poziomu C (commit `a064451`), a następnie eksperyment `MLPClassifier` na zapisanych 576 cechach `MobileNetV3 Small` (`hidden=(256,)`, `alpha=0.01`, `validation macro-F1 = 0.9245`, błędy górnej garderoby `467 < 538` — hipoteza potwierdzona), porównanie A/B/C, koszt i zapis wyników w `results/validation/`. `Final test` nieużywany. |
| 2026-12-05 | 5 | Zapis i zamrożenie finalnego systemu (`extension_mobilenetv3_mlp`) w `final_system.md` (commit `211c6a9`, tag `final-freeze`), a następnie jednorazowa ewaluacja na `final test` bez ponownego treningu (`macro-F1 = 0.9241`, `accuracy = 0.9241`, `Δ = -0.0004` vs `validation`), analiza błędów, kosztu, ryzyk etycznych oraz finalne README (tag `task-5`). |

## Licencja projektu

MIT. Dane Fashion-MNIST są używane zgodnie z licencją MIT (Zalando SE) opisaną w sekcji „Dane i licencja”.
