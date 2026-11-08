# Zgłoszenie tematu

Odpowiedź mieści się na jednej stronie. Projekt dotyczy nadzorowanej klasyfikacji jednolabelowej: każdy przykład ma dokładnie jedną klasę.

1. Roboczy tytuł:
2. Modalność (tekst, obraz, audio albo dane multimodalne):
3. Problem klasyfikacji (co jest klasą i ile jest klas):
4. Pytanie eksperymentalne (co chcesz sprawdzić):
5. Źródło danych (link):
6. Przybliżona wielkość zbioru:
7. Lista klas i sposób oznaczenia etykiet:
8. Licencja danych:
9. Proponowana jednostka generalizacji:
10. Planowany baseline:
11. Wstępny pomysł na model pretrained:
12. Potencjalne ograniczenia obliczeniowe:
13. Dane osobowe, wrażliwe albo z ograniczeniami dostępu lub redystrybucji (tak albo nie; jeśli tak, jak je przechowasz):

---

## Temat 1 - klasyfikacja ubrań

1. **Roboczy tytuł:** Rozpoznawanie kategorii ubrań - porównanie prostego klasyfikatora z modelem pretrained.
2. **Modalność:** zdjęcia produktów w skali szarości.
3. **Problem klasyfikacji:** przypisanie zdjęcia do jednej z 10 kategorii produktów. Każde zdjęcie ma jedną etykietę, więc jest to klasyfikacja jednolabelowa.
4. **Pytanie eksperymentalne:** Czy cechy z gotowego modelu MobileNetV3 pozwolą uzyskać lepszy wynik macro-F1 niż regresja logistyczna na pikselach? Dodatkowo zostanie sprawdzone, czy mała sieć MLP na tych samych cechach poprawi wynik względem regresji logistycznej.
5. **Źródło danych:** zbiór [Fashion-MNIST od Zalando Research](https://github.com/zalandoresearch/fashion-mnist), dostępny przez `torchvision.datasets.FashionMNIST`.
6. **Przybliżona wielkość zbioru:** 70 000 obrazów o rozmiarze 28 × 28 pikseli, w tym 60 000 treningowych i 10 000 testowych. Z części treningowej zostanie wydzielone około 10 000 obrazów do walidacji. Ostateczne liczby zostaną podane po sprawdzeniu duplikatów.
7. **Klasy i etykiety:** 0 T-shirt/top, 1 Trouser, 2 Pullover, 3 Dress, 4 Coat, 5 Sandal, 6 Shirt, 7 Sneaker, 8 Bag, 9 Ankle boot. Wykorzystane zostaną gotowe etykiety dostarczone ze zbiorem.
8. **Licencja danych:** [MIT](https://github.com/zalandoresearch/fashion-mnist/blob/master/LICENSE).
9. **Jednostka generalizacji:** nowe zdjęcie produktu podobne do zdjęć ze zbioru. Przed ustaleniem ostatecznego podziału zostaną sprawdzone powtarzające się i bardzo podobne obrazy.
10. **Planowany baseline:** regresja logistyczna na wartościach pikseli przeskalowanych do zakresu [0, 1]. Dodatkowym punktem odniesienia będzie `DummyClassifier`, który zawsze wybiera najczęstszą klasę. Główną miarą oceny będzie macro-F1, a pomocniczo accuracy i F1 dla każdej klasy.
11. **Model pretrained:** [MobileNetV3 Small z wagami ImageNet-1K](https://docs.pytorch.org/vision/stable/models/generated/torchvision.models.mobilenet_v3_small.html), bez douczania jego wag. Na cechach po global average pooling zostanie nauczona regresja logistyczna. Kanał szarości zostanie powielony do trzech kanałów, a obrazy przygotowane zgodnie z wymaganiami modelu. Rozszerzeniem będzie zastąpienie regresji małą siecią MLP.
12. **Ograniczenia obliczeniowe:** dostępna jest własna karta RTX 4080 SUPER, która zostanie wykorzystana do obliczenia cech obrazów. Baseline będzie uruchomiony na CPU. Cechy będą liczone partiami i zapisane do ponownego użycia. Projekt będzie możliwy do wykonania również na darmowych zasobach, np. w Colabie. Czas obliczeń i użyty sprzęt zostaną opisane w wynikach.
13. **Dane osobowe, wrażliwe i dostęp:** nie. Zbiór zawiera zdjęcia produktów i jest publicznie dostępny na licencji MIT.
