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
| Podejście pretrained | 3 | | | | |
| Rozszerzenie | 4 | | | | |

### Zadanie 2 — baseline (poziom A)

Szczegóły, wykresy i pełne tabele znajdują się w [notebooks/02_baseline.ipynb](notebooks/02_baseline.ipynb) oraz w [results/experiment_log.md](results/experiment_log.md).

1. **Pipeline i uzasadnienie preprocessingu:** wszystkie modele działają wyłącznie na danych z `train` (`49 926` obrazów) i `validation` (`9 986` obrazów) wczytanych przez `load_train_val()` z [src/fmnist.py](src/fmnist.py) — plik testowy i `splits/test_ids.csv` nie są otwierane. Wewnątrz `sklearn.pipeline.Pipeline` obrazy 28 × 28 są spłaszczane do 784 cech i dzielone przez `255.0` (`flatten_and_scale`). Świadomie pominięto `StandardScaler`: wszystkie piksele są już w tej samej skali `[0, 1]`, a na samym `train` 11/784 pikseli brzegowych ma `std < 0.01` (49/784 ma `std < 0.05`), więc dzielenie przez odchylenie standardowe wzmacniałoby szum czarnego tła. Pominięto też PCA i augmentacje, aby zachować czysty, interpretowalny baseline dla porównania z Zadaniem 3.
2. **Wybór hiperparametru `C`:** dla `LogisticRegression(solver="lbfgs", max_iter=1000, random_state=42)` sprawdzono siatkę `C ∈ {0.01, 0.1, 1.0, 10.0}`. Wszystkie modele zbiegły bez ostrzeżeń (`n_iter` od 185 do 940); `train macro-F1` rośnie monotonicznie (`0.8570 → 0.8868`), a optimum na `validation` osiągnięto dla `C = 0.1` (`macro-F1 = 0.8527`, `accuracy = 0.8534`; powyżej `0.1` wynik spada do `0.8439` przy `C = 10.0`). Wytrenowany `Pipeline` zapisano w [results/validation/baseline_logreg.joblib](results/validation/baseline_logreg.joblib) (`31.9 KB`), a metryki i predykcje w [results/validation/](results/validation/). Całkowity `RSS` procesu (~`959–1022 MB`) obejmuje bazowe ~`805 MB` po załadowaniu `torch`/`torchvision` w `src/fmnist.py`; faktyczny przyrost dla `LogisticRegression` ponad `DummyClassifier` to ok. `64 MB` (`ΔRSS = 217 MB` vs `154 MB`).
3. **Macierz pomyłek i analiza 5 błędów:** na `validation` popełniono `1 464` błędy (`14.66%`). Klasy o wyraźnej sylwetce mają wysokie F1 (`Trouser` `0.9708`, `Bag` `0.9518`, `Ankle boot` `0.9388`, `Sandal` `0.9274`, `Sneaker` `0.9262`), natomiast **`906` (`61.9%`)** błędów skupia się między czterema klasami górnej garderoby (`Shirt → T-shirt/top`: `161`, `Pullover → Coat`: `130`, `Shirt → Pullover`: `114`, `Shirt → Coat`: `103`, `Coat → Pullover`: `99`), a **`194` (`13.3%`)** w klastrze obuwia (`Sandal → Sneaker`: `45`, `Ankle boot → Sneaker`: `42`). Analiza 5 konkretnych błędów z obu klastrów (`train_54980`, `train_49500`, `train_15570`, `train_59990`, `train_52717`) wskazuje jako główne hipotezy przyczyn: (a) silne uzależnienie liniowych wag `Shirt` od obecności długich rękawów (`train_54980` mylony z `T-shirt/top`, `p=0.99`), (b) maskowanie detali kroju przez kontrastowy wzór lub nadruk (`train_15570`, `train_49500`), (c) nakładanie się sylwetki krótszych okryć wierzchnich i swetrów (`train_59990`), oraz (d) płaską podeszwę sandałów bez obcasa przypominającą w 28 × 28 profil sneakersów (`train_52717`, `p=0.99`).

Wynik na final test, wyłącznie dla finalnego systemu i dopiero po utworzeniu tagu `final-freeze`:

| System | Metryka główna | Metryki pomocnicze |
|---|---|---|
| [nazwa z `final_system.md`] | | |

## Finalny system (Zadanie 5)

Pełny zapis jest w `final_system.md`. [Krótkie uzasadnienie wyboru na podstawie validation.]

## Reprodukcja

1. **Środowisko:** Python 3.13.17 w wirtualnym środowisku `.venv`. Biblioteki są w `requirements.txt` (`pip install -r requirements.txt`, dla Zadania 2 dopisano jawnie używane `joblib==1.6.0` i `psutil==7.2.2`). Wersja torch z obsługą GPU: `pip install torch==2.14.1 torchvision==0.29.1 --index-url https://download.pytorch.org/whl/cu126`.
2. **Dane:** pobierane automatycznie do `data/raw/`, który jest w `.gitignore`.
3. **Próbka:** `data/sample/` zawiera 20 obrazów z train (po 2 z każdej klasy) i plik `labels.csv`. Tworzy je ostatnia komórka notebooka.
4. **Kolejność uruchamiania:** oba notebooki uruchamiane są z katalogu `notebooks/` (wspólny kod jest w `src/fmnist.py`):
    * Zadanie 1: `notebooks/01_data_and_protocol.ipynb` (audyt i utworzenie `splits/`);
    * Zadanie 2: `notebooks/02_baseline.ipynb` (wczytuje wyłącznie `train` i `validation` ze `splits/`, bez `final test`, zapisuje wyniki do `results/validation/`).
5. **Sprzęt i czas:**
    * Zadanie 1: odległości między obrazami liczone są na karcie RTX 4080 SUPER, co zajmuje około minuty (na CPU kilka minut);
    * Zadanie 2: całość liczona wyłącznie na CPU (`Intel Core i9-14900K`, `63.7 GB` RAM, bez GPU); trening wybranego `LogisticRegression` (`C=0.1`) trwa ok. `10.2 s` (cała siatka 4 wartości `C` ok. `112.5 s`, `DummyClassifier` `< 0.2 s`).
6. **Wersja podziału:** wiążące są pliki podziału zapisane w repozytorium. Na innym sprzęcie odległości liczone w float32 mogą minimalnie różnić się na granicy progu, a inna wersja scikit-learn może inaczej przydzielić grupy do validation. Dlatego kolejne etapy wczytują identyfikatory z `splits/` i nie tworzą podziału od nowa.

## Ograniczenia

1. Jednostką generalizacji jest zdjęcie, a nie produkt, ponieważ zbiór nie ma identyfikatora produktu. Wykrywanie bliskich duplikatów (również po odbiciu i przesunięciu do 2 pikseli) nie wychwyci tego samego produktu sfotografowanego inaczej, obróconego, przeskalowanego albo przesuniętego o więcej pikseli. Wynik nie pozwala więc na pewne wnioski o nowych modelach ubrań.
2. Próg RMSE ≤ 0.05 został ustalony na podstawie oglądania par, a nie gotowej reguły. Między 0.05 a 0.07 nadal pojedynczo trafiają się pary wyglądające na ten sam produkt, więc niewielka część takich par może znaleźć się po obu stronach podziału. Wyższy próg tego nie rozwiązuje, bo łączy też wiele różnych produktów.
3. Niska rozdzielczość (28 × 28) i skala szarości wyraźnie różnią się od danych ImageNet. Powiększenie obrazu nie dodaje informacji, więc wynik modelu pretrained dotyczy tego konkretnego przeniesienia między domenami, a nie MobileNetV3 w ogóle.
4. Wszystkie obrazy pochodzą z jednego sklepu i mają jeden styl zdjęć, więc wyników nie można automatycznie przenieść na inne zdjęcia ubrań.
5. Model liniowy na surowych pikselach (`LogisticRegression`) nie jest odporny na różnice długości rękawów, kroju, kołnierzyka ani kontrastowych wzorów na ubraniach, co powoduje silne nakładanie się klas `Shirt`, `T-shirt/top`, `Pullover` i `Coat`.
6. Wynik `macro-F1 = 0.8527` na `validation` po wyborze parametru `C` na tym samym zbiorze jest estymatą deweloperską, a nie niezależną oceną końcową.

## Dziennik zmian

| Data | Zadanie | Co zmieniono i dlaczego |
|---|---|---|
| 2026-11-08 | 1 | Audyt danych, grupowanie bliskich duplikatów (RMSE ≤ 0.05, również po odbiciu i przesunięciu), usunięcie z train 88 kopii obrazów testowych, podział train / validation (StratifiedGroupKFold, seed 42), zamrożenie oficjalnego testu jako final test. |
| 2026-11-28 | 2 | Trivial baseline (`DummyClassifier` `most_frequent` oraz kontrolnie `stratified`) i baseline poziomu A (piksele `[0, 1]` + `LogisticRegression` w `Pipeline`, dobór `C` na `validation`, macierz pomyłek, analiza 5 błędów, zapis wyników i modelu `.joblib` w `results/validation/`, dziennik eksperymentów). `Final test` nieużywany. |

## Licencja projektu

MIT. Dane Fashion-MNIST są używane zgodnie z licencją MIT (Zalando SE) opisaną w sekcji „Dane i licencja”.
