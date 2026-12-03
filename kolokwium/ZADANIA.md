# Zadania treningowe do kolokwium

Najpierw spróbuj samodzielnie, a potem rozwiń odpowiedzi. Jeśli czegoś nie rozumiesz, wróć do odpowiedniego rozdziału [opracowania](README.md). Uruchamiaj polecenia z katalogu `kolokwium/`.

## 1. Terminal i podstawy

1. Utwórz katalog `cwiczenia`, wejdź do niego i utwórz pusty plik `wynik.txt`. Sprawdź bieżący katalog i wyświetl także ukryte pliki.
2. Co robi `python3 program.py 4 > wynik.txt`? Co zmieni się po zastąpieniu `>` przez `>>`?
3. Wyjaśnij różnicę między `dane/liczby.txt` i `/home/ania/liczby.txt`. Co robi `..`?
4. Własnymi słowami wyjaśnij, czym różnią się powłoka, terminal i system operacyjny. Podaj dwa powody używania Pythona i jedno ograniczenie.

<details><summary>Odpowiedzi</summary>

1. `mkdir cwiczenia`, `cd cwiczenia`, `touch wynik.txt`, `pwd`, `ls -a`.
2. Uruchamia program z argumentem `4`, a standardowe wyjście zapisuje do pliku, nadpisując go. `>>` dopisuje do końca. Komunikaty na stderr nie są przekierowane przez samo `>`.
3. Pierwsza ścieżka jest względna wobec bieżącego katalogu, druga absolutna, od `/`. `..` oznacza katalog nadrzędny.
4. System operacyjny zarządza zasobami; powłoka interpretuje polecenia; terminal umożliwia interakcję z powłoką. Python jest czytelny i ma bogate biblioteki; kod w Pythonie bywa wolniejszy od kompilowanego kodu C.

</details>

## 2. Wyrażenia i napisy

5. Bez uruchamiania kodu podaj wynik: `17 // 5`, `17 % 5`, `-7 // 2`, `2 ** 3 ** 2`, `"3" * 3`, `bool("False")`.
6. Dla `s = "Python"` podaj `s[0]`, `s[-1]`, `s[1:4]`, `s[::-1]`. Czy `s[0] = "J"` zadziała?
7. Jaka jest różnica między `=` i `==`? Co zwróci `3 < 5 and not 2 == 2`?
8. Pobierz od użytkownika liczbę całkowitą i wypisz jej resztę z dzielenia przez 7. Dlaczego potrzebujesz `int()`?

<details><summary>Odpowiedzi</summary>

5. Odpowiednio: `3`, `2`, `-4`, `512`, `"333"`, `True`. Niepusty napis jest prawdziwy.
6. `"P"`, `"n"`, `"yth"`, `"nohtyP"`. Przypisanie się nie uda: `str` jest niemutowalny.
7. `=` przypisuje wartość, `==` porównuje. Wynik to `False`.
8. `n = int(input("Liczba: ")); print(n % 7)`. `input()` zwraca napis, a `%` ma działać na liczbach.

</details>

## 3. Funkcje, warunki i pętle

9. Napisz funkcję zwracającą `True`, gdy liczba jest parzysta, i `False` w przeciwnym przypadku. Czym `return` różni się od `print`?
10. Napisz funkcję sprawdzającą, czy liczba jest pierwsza. Sprawdź ją dla `1`, `2`, `9`, `25` i `97`. Dlaczego `return True` musi znaleźć się za pętlą?
11. Oblicz `5!` iteracyjnie. Co wynosi `0!`? Wyjaśnij, czym w rekurencji jest warunek stopu.
12. Napisz funkcję sumującą cyfry liczby całkowitej, również ujemnej: dla `-123` ma zwrócić `6`. Co z `0`?
13. Co wypisze `list(range(1, 8, 2))`? Czym różnią się `break` i `continue`?

<details><summary>Przykładowe rozwiązania</summary>

9. `def parzysta(n): return n % 2 == 0`. `return` przekazuje wynik wywołującemu i kończy funkcję; `print` tylko wypisuje.

10. Liczba pierwsza jest większa od 1 i ma dokładnie dwa dodatnie dzielniki:

```python
def pierwsza(n):
    if n < 2:
        return False
    for d in range(2, n):
        if n % d == 0:
            return False
    return True
```

Wyniki: `False`, `True`, `False`, `False`, `True`. Wcześniejszy `return True` zakończyłby sprawdzanie po pierwszym niedzielącym dzielniku. Wersja w [pierwsza.py](03_funkcje_warunki/pierwsza.py) sprawdza tylko dzielniki do pierwiastka.

11. `wynik = 1`, następnie `for i in range(1, 6): wynik *= i` daje `120`; `0! = 1`. Warunek stopu kończy kolejne wywołania funkcji rekurencyjnej.

12.

```python
def suma_cyfr(n):
    n = abs(n)
    suma = 0
    while n > 0:
        suma += n % 10
        n //= 10
    return suma
```

Dla zera pętla nie wykonuje się ani razu i funkcja zwraca `0`.

13. `[1, 3, 5, 7]`. `break` kończy pętlę; `continue` pomija resztę bieżącej iteracji.

</details>

## 4. Kolekcje i pliki

14. Jaka jest różnica między listą, krotką, zbiorem i słownikiem? Jak utworzyć pusty zbiór?
15. Policz wystąpienia znaków w `"ala"` za pomocą słownika. Jaki błąd może wystąpić przy `d[znak] += 1`, gdy klucza jeszcze nie ma?
16. Dla liczb `[2, 2, 4, 7]` wypisz brakujące liczby całkowite od minimum do maksimum włącznie. Dlaczego duplikaty nie powinny zmieniać wyniku?
17. Zapisz program wczytujący plik podany jako pierwszy argument wiersza poleceń i wypisujący długość każdej linii bez znaku nowej linii. Co oznacza `with`?
18. Zdefiniuj palindrom. Napisz warunek wykrywający palindrom w napisie `s`, ignorując wielkość liter. Czym para słów lustrzanych różni się od palindromu?
19. Co dzieje się po otwarciu istniejącego pliku w trybie `"w"`? Jak bezpiecznie dopisywać?

<details><summary>Przykładowe rozwiązania</summary>

14. Lista jest uporządkowana i zmienna; krotka uporządkowana i niemutowalna; zbiór przechowuje unikalne elementy bez gwarantowanej kolejności; słownik mapuje klucze na wartości. Pusty zbiór: `set()`; `{}` to pusty słownik.

15.

```python
d = {}
for znak in "ala":
    d[znak] = d.get(znak, 0) + 1
print(d)  # {'a': 2, 'l': 1}
```

Bez wartości początkowej dostęp do nieobecnego klucza powoduje `KeyError`.

16. `liczby = {2, 2, 4, 7}`; `sorted(set(range(min(liczby), max(liczby) + 1)) - liczby)` daje `[3, 5, 6]`. Liczy się obecność liczby, nie liczba jej wystąpień.

17.

```python
import sys
with open(sys.argv[1], encoding="utf-8") as plik:
    for linia in plik:
        print(len(linia.rstrip("\n")))
```

`with` zamyka plik także wtedy, gdy w bloku wystąpi wyjątek. Dla braku argumentu program zgłosi `IndexError` — w pełnym programie należy to obsłużyć.

18. Palindrom czyta się tak samo w obu kierunkach, np. `kajak`: `s.lower() == s.lower()[::-1]`. Para lustrzana składa się z dwóch różnych słów, np. `stressed` i `desserts`.

19. `"w"` nadpisuje istniejącą zawartość; tryb `"a"` dopisuje na końcu.

</details>

## 5. Próba praktyczna

Napisz bez podglądania program przyjmujący ścieżkę do tekstu. Ma wypisać 10 najczęstszych słów, ignorując wielkość liter i interpunkcję na końcach słów. Pomijaj elementy zawierające znaki inne niż litery. Uruchom go na `dane/ulysses.txt`. Następnie sprawdź zachowanie dla pustego pliku i brakującego argumentu.

<details><summary>Jedno z możliwych rozwiązań</summary>

```python
import sys
import string
from collections import Counter

if len(sys.argv) != 2:
    sys.exit(f"Użycie: {sys.argv[0]} PLIK")
licznik = Counter()
try:
    with open(sys.argv[1], encoding="utf-8") as plik:
        for linia in plik:
            for fragment in linia.split():
                slowo = fragment.strip(string.punctuation).lower()
                if slowo.isalpha():
                    licznik[slowo] += 1
except OSError as blad:
    sys.exit(f"Nie można odczytać pliku: {blad}")
for slowo, liczba in licznik.most_common(10):
    print(slowo, liczba)
```

Pusty plik nie daje wyników. `string.punctuation` zawiera angielskie znaki interpunkcyjne ASCII; nie usuwa całej interpunkcji Unicode. `strip` usuwa je tylko z końców, a nie ze środka słowa.

</details>
