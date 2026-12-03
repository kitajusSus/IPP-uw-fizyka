# Kolokwium: Unix/Linux + Python. Opracowanie
## Spis treści
1. [Mapa folderu: co jest czym](#0-mapa-folderu)
2. [Unix/Linux: podstawy pracy w terminalu](#1-unixlinux)
3. [Po co programujemy? Języki programowania, dlaczego Python](#2-po-co-programowanie-i-dlaczego-python)
4. [Stałe, zmienne, literały, typy danych](#3-stałe-zmienne-literały-typy)
5. [Wyrażenia i instrukcje: arytmetyka, logika, napisy](#4-wyrażenia-i-instrukcje)
6. [Funkcje i instrukcje warunkowe](#5-funkcje-i-warunki)
7. [Typy sekwencyjne i iteracja](#6-sekwencje-i-iteracja)
8. [Kolekcje: dict, set](#7-kolekcje)
9. [Wejście/wyjście, pliki, argumenty](#8-wejściewyjście-i-pliki)
10. [Typowe błędy )](#9-typowe-błędy)
11. [Ściąga na ostatnią chwilę](#10-ściąga-na-ostatnią-chwilę)
---

## 0. Mapa folderu

```
kolokwium/
├── README.md                  ← to opracowanie
├── ZADANIA.md                 ← zadania treningowe z rozwiązaniami
├── dane/
│   ├── ulysses.txt            ← "Ulysses" Joyce'a (kopia z Python/Ulysses.txt; drugi plik był w zajecia6/)
│   └── numbers.txt            ← liczby, jedna na linię
├── 01_unix/komendy.sh                 ← ściąga komend terminala
├── 02_zmienne_wyrazenia/
│   ├── witaj.py               ← input/print
│   ├── reszta.py              ← int(), %, //
│   ├── operatory_demo.py      ← typy, literały, arytmetyka, logika
│   └── napisy_demo.py         ← wszystko o str
├── 03_funkcje_warunki/
│   ├── wiek.py                ← sys.argv + if/elif/else + try/except
│   ├── pierwsza.py            ← czy liczba pierwsza
│   ├── silnia.py              ← rekurencja a iteracja
│   ├── fibonacci.py           ← rekurencja a iteracja
│   ├── rozklad.py             ← rozkład na czynniki pierwsze (while)
│   └── funkcje_demo.py        ← parametry, return, zasięg, lambda, match
├── 04_sekwencje_petle/
│   ├── suma_cyfr.py           ← while / for / sum(generator)
│   ├── zgadywanka.py          ← while True + break, random
│   └── sekwencje_demo.py      ← list, tuple, range, enumerate, zip, comprehension
├── 05_kolekcje/
│   ├── licz_znaki.py          ← dict jako licznik, Counter
│   ├── unikalne_slowa.py      ← set, string.punctuation
│   ├── brakujace_liczby.py    ← operacje na zbiorach
│   └── kolekcje_demo.py       ← dict i set od A do Z
└── 06_pliki/
    ├── najdluzsza_linia.py    ← czytanie pliku linia po linii
    ├── palindromy.py          ← s[::-1]
    ├── lustrzane_slowa.py     ← pary słów-odwrotności
    ├── losowe.py              ← random, zapis do pliku, histogram
    └── pliki_demo.py          ← print, open, tryby, read/readline/readlines
```

---
| Komenda | Co robi |
|---|---|
| `pwd` | gdzie jestem |
| `ls`, `ls -la` | lista plików (długa, z ukrytymi) |
| `cd kat`, `cd ..`, `cd ~` | zmiana katalogu |
| `mkdir kat`, `mkdir -p a/b` | utwórz katalog |
| `touch plik.py` | utwórz pusty plik |
| `cp a b`, `mv a b`, `rm a`, `rm -r kat` | kopiuj, przenieś/zmień nazwę, usuń (bez kosza!) |
| `cat`, `less`, `head -n 5`, `tail -n 5` | podgląd pliku |
| `wc -l plik` | policz linie (`-w` słowa, `-c` bajty) |
| `grep wzorzec plik` | szukaj linii z wzorcem |
| `sort`, `uniq`, `sort -n` | sortowanie, usuwanie sąsiednich duplikatów |
| `echo tekst` | wypisz tekst |
| `man komenda` | podręcznik |
| `chmod +x plik` | nadaj prawo wykonywania |

### Wildcardy, przekierowania, potoki
- `*` = dowolny ciąg znaków, `?` = jeden znak. **To powłoka** rozwija `*.py` na listę plików
  *zanim* uruchomi program (stąd `echo ./*.py` wypisuje nazwy plików).
- `>` zapis do pliku (nadpisuje), `>>` dopisanie, `<` wejście z pliku, `2>` stderr do pliku.
- `|` (potok) przekazuje wyjście jednej komendy na wejście drugiej:
  `cat ulysses.txt | wc -l`, `python3 unikalne_slowa.py | head`.

### Uprawnienia
`ls -l` pokazuje np. `-rwxr-xr--`: typ (`-` plik, `d` katalog), potem 3×3 bity
**r**ead/**w**rite/e**x**ecute dla: właściciela, grupy, reszty. `chmod +x skrypt.py` dodaje `x`.

### Uruchamianie Pythona
```bash
python3                    # tryb interaktywny (REPL): wpisujesz i od razu widzisz wynik
python3 skrypt.py 5 abc    # sys.argv == ['skrypt.py', '5', 'abc']
chmod +x skrypt.py
./skrypt.py 5              # działa dzięki pierwszej linii (shebang):
                           #   #! /usr/bin/env python3
echo $?                    # kod wyjścia: 0 = sukces, inny = błąd
```
`Ctrl-C` przerywa program, `Ctrl-D` kończy wejście (EOF), `Tab` dopełnia nazwy,
strzałka ↑ to historia komend.

---

## 2. Po co programowanie i dlaczego Python

**Program** to precyzyjny przepis (algorytm) zapisany w języku zrozumiałym dla komputera.
Programujemy, żeby **automatyzować** powtarzalną pracę, **przetwarzać dane** (np. policzyć
słowa w 1,5 MB tekstu w ułamek sekundy), **liczyć/symulować** (fizyka!) i **sterować** urządzeniami.

Środki: **algorytm** (co zrobić krok po kroku), **język programowania** (jak to zapisać),
**narzędzia** (edytor, interpreter/kompilator, terminal, debugger, biblioteki).

### Języki programowania
- **Kod maszynowy / asembler**: niski poziom, bezpośrednio dla procesora.
- **Języki wysokiego poziomu** (C, Java, Python…): czytelne dla człowieka.
- **Kompilowane** (C, C++, Fortran): kompilator tłumaczy cały program na kod maszynowy
  *przed* uruchomieniem. Szybkie, ale cykl jest dłuższy: edycja → kompilacja → uruchomienie.
- **Interpretowane** (Python, bash): interpreter wykonuje program na bieżąco, instrukcja po
  instrukcji. (Formalnie Python kompiluje do *bytecode* `.pyc` wykonywanego przez maszynę wirtualną.)
- **Typowanie statyczne** (C: `int x;`, typ ustalony z góry) a **dynamiczne** (Python: typ
  ma wartość, nie zmienna; `x = 5` potem `x = "a"` jest OK).

### Dlaczego Python?
- **Czytelna, prosta składnia**: bloki wyznaczają wcięcia, nie klamry `{}`; kod wygląda jak pseudokod.
- **Interpretowany + REPL**: szybkie eksperymentowanie, brak kompilacji.
- **Dynamiczne typowanie, automatyczne zarządzanie pamięcią** (garbage collector).
- **"Batteries included"**: bogata biblioteka standardowa (`sys`, `os`, `random`, `string`, `collections`, `math`).
- **Ogromny ekosystem naukowy**: `numpy`, `matplotlib`, `scipy`, `pandas` (stąd popularność w fizyce i data science).
- Darmowy, open source, wieloplatformowy, ogromna społeczność.
- **Wady**: wolniejszy niż C/Fortran (dlatego ciężkie obliczenia robi `numpy`, napisane w C);
  błędy typów wychodzą dopiero w czasie działania.

---

## 3. Stałe, zmienne, literały, typy

- **Literał** to wartość wpisana wprost w kod: `42`, `3.14`, `"ala"`, `True`, `None`, `[1, 2]`.
- **Zmienna** to *nazwa* wskazująca na obiekt w pamięci. Tworzy ją przypisanie `x = 5`
  (bez deklaracji). Ta sama nazwa może później wskazywać obiekt innego typu.
- **Stała**: Python nie ma prawdziwych stałych. Umowa: nazwa WIELKIMI_LITERAMI (`DZIELNIK = 7`)
  oznacza "nie zmieniaj". Wbudowane stałe to `True`, `False`, `None`.
- **Nazwy**: litery, cyfry, `_`, nie mogą zaczynać się cyfrą, wielkość liter ma znaczenie, nie
  mogą być słowem kluczowym (`if`, `for`, `def`…). **Nie przesłaniaj nazw wbudowanych**
  (`list`, `str`, `dict`, `sum`, `max`, `input`, `bytes`): w kodzie z zajęć to się zdarzało.

### Podstawowe typy
| Typ | Przykład | Uwagi |
|---|---|---|
| `int` | `42`, `-7`, `0xFF`, `1_000` | dowolnie duże (bez overflow!) |
| `float` | `3.14`, `2e3`, `.5` | przybliżone: `0.1 + 0.2 != 0.3` |
| `complex` | `1 + 2j` | |
| `bool` | `True`, `False` | podtyp int: `True + True == 2` |
| `str` | `'a'`, `"a"`, `"""wiele linii"""` | niemutowalny |
| `NoneType` | `None` | "brak wartości", zwraca go funkcja bez `return` |
| `list`, `tuple`, `dict`, `set` | `[1]`, `(1,)`, `{"a": 1}`, `{1}` | patrz §6–7 |

- `type(x)` zwraca typ, `isinstance(x, int)` sprawdza typ.
- **Konwersje**: `int("12")`, `int(3.9) == 3` (obcina), `float("2.5")`, `str(12)`, `bool(x)`,
  `list("abc") == ['a','b','c']`. `int("abc")` i `int("3.5")` rzucają **ValueError**.
- **Prawdziwość (truthiness)**: fałszywe są `0`, `0.0`, `""`, `[]`, `()`, `{}`, `set()`, `None`.
  Wszystko inne jest prawdziwe (także `"0"` i `" "`!).

Demonstracja: [operatory_demo.py](02_zmienne_wyrazenia/operatory_demo.py).

---

## 4. Wyrażenia i instrukcje

- **Wyrażenie** (expression) *ma wartość*: `2 + 3`, `x > 5`, `len(s)`, `f(x)`.
- **Instrukcja** (statement) *coś robi*: przypisanie `x = 5`, `if`, `for`, `while`, `def`,
  `return`, `import`. Wyrażenie może stać jako instrukcja (`print(x)`), ale nie odwrotnie.

### Arytmetyka
| Operator | Znaczenie | Przykład |
|---|---|---|
| `+ - *` | dodawanie, odejmowanie, mnożenie | |
| `/` | dzielenie, **zawsze float** | `7 / 2 == 3.5`, `4 / 2 == 2.0` |
| `//` | dzielenie całkowite (**floor**, w dół) | `7 // 2 == 3`, `-7 // 2 == -4` |
| `%` | reszta (modulo) | `7 % 2 == 1`, `n % 2 == 0` znaczy, że n jest parzyste |
| `**` | potęga | `2 ** 10 == 1024`, `n ** 0.5` to pierwiastek |

**Kolejność**: `**` > jednoargumentowy `-` > `* / // %` > `+ -` > porównania > `not` > `and` > `or`.
Uwaga: `-2 ** 2 == -4`. W razie wątpliwości stawiaj nawiasy.
Zawsze `a == (a // b) * b + a % b`.
Triki z cyframi: `n % 10` to ostatnia cyfra, `n // 10` obcina ostatnią cyfrę (patrz [suma_cyfr.py](04_sekwencje_petle/suma_cyfr.py)).

Przypisania złożone: `x += 1`, `x -= 2`, `x *= 3`, `x //= 10`, `x %= 7`.
Wielokrotne: `a, b = 1, 2`; zamiana: `a, b = b, a`. (Nie ma `x++`!)

### Porównania i logika
- `==`, `!=`, `<`, `<=`, `>`, `>=`. **`=` to przypisanie, `==` to porównanie.**
- Łańcuchy porównań: `1 < x < 18` znaczy `1 < x and x < 18`.
- `is` sprawdza tożsamość obiektu (używaj tylko z `None`: `if x is None`).
- `in` / `not in`: przynależność (`"a" in "kot"`, `3 in [1,2,3]`, `klucz in dict`).
- `and`, `or`, `not`. **Leniwe (short-circuit)**: `and` nie liczy prawej strony, jeśli lewa jest
  fałszywa; `or` nie liczy, jeśli lewa jest prawdziwa. Dlatego najtańszy warunek (albo ten
  chroniący przed błędem) dajemy pierwszy: `if len(s) > 0 and s[0] == "-"`.
- `and`/`or` zwracają jeden z operandów: `0 or "x" == "x"`, `name = input() or "anonim"`.

| A | B | A and B | A or B |
|---|---|---|---|
| T | T | T | T |
| T | F | F | T |
| F | T | F | T |
| F | F | F | F |

### Napisy (str)
Pełna demonstracja: [napisy_demo.py](02_zmienne_wyrazenia/napisy_demo.py).
- Indeksy od **0**; `s[-1]` to ostatni znak. `s[i]` poza zakresem rzuca IndexError.
- **Wycinki** `s[start:stop:krok]`, `stop` nie wchodzi: `"Python"[1:4] == "yth"`,
  `s[::-1]` to odwrócony napis, a `s == s[::-1]` oznacza palindrom.
- **Niemutowalne**: `s[0] = "x"` rzuca błąd; metody zwracają **nowy** napis (`s.upper()` nie zmienia `s`!
  trzeba `s = s.upper()`).
- `+` łączy, `*` powtarza (`"*" * 60`), `len(s)`, `in`.
- Metody: `strip()`/`rstrip("\n")`, `lower()`/`upper()`, `split()`/`split(",")`,
  `"sep".join(lista)`, `replace(a, b)`, `find(x)` (-1 gdy brak), `count(x)`,
  `startswith`/`endswith`, `isdigit()`/`isalpha()`/`isalnum()`.
- `"-5".isdigit()` daje `False` (minus nie jest cyfrą).
- `split()` bez argumentu dzieli po dowolnych białych znakach i ignoruje wielokrotne spacje.
- Formatowanie: `f"{x}"`, `f"{pi:.2f}"`, `f"{n:5}"`, `f"{s!r}"` (repr).
  Znaki specjalne: `\n` nowa linia, `\t` tabulator, `\\` backslash.
- `ord("A") == 65`, `chr(65) == "A"`; `string.punctuation`, `string.ascii_letters`.

---

## 5. Funkcje i warunki

### Instrukcja warunkowa
```python
if warunek:
    ...            # blok = WCIĘCIE (4 spacje). Wcięcia to składnia, nie styl!
elif inny:         # dowolnie wiele elif; sprawdzane po kolei
    ...            # wykona się TYLKO pierwsza pasująca gałąź
else:              # opcjonalne: gdy nic nie pasowało
    ...
```
- Wyrażenie warunkowe: `x = "parzysta" if n % 2 == 0 else "nieparzysta"`.
- Gdy warunki z `elif` pokrywają cały zakres, `else` jest nieosiągalne (tak było w task1.py).
- `match`/`case` (Python 3.10+) to dopasowanie wzorców (w [funkcje_demo.py](03_funkcje_warunki/funkcje_demo.py)).

### Funkcje
```python
def nazwa(param1, param2=domyslna) -> typ_wyniku:   # type hints są opcjonalne
    """docstring: co robi funkcja"""
    ...
    return wynik          # bez return funkcja zwraca None
```
- **Po co?** Żeby nie powtarzać kodu, dzielić problem na części, nadawać nazwy, testować.
- **Parametr** to nazwa w definicji, **argument** to wartość przy wywołaniu.
  Argumenty pozycyjne `f(1, 2)` i nazwane `f(b=2, a=1)`.
- `return` **natychmiast kończy** funkcję. Można zwrócić kilka wartości (krotkę): `return a, b`.
- `print` ≠ `return`: `print` tylko wyświetla, `return` oddaje wartość do dalszego użycia.
- **Zasięg**: zmienne utworzone w funkcji są lokalne. Przypisanie w funkcji tworzy lokalną
  zmienną, nawet jeśli istnieje globalna o tej nazwie.
- **Rekurencja**: funkcja wywołuje samą siebie. Musi mieć **warunek stopu**!
  Przykłady: [silnia.py](03_funkcje_warunki/silnia.py), [fibonacci.py](03_funkcje_warunki/fibonacci.py).
  Rekurencyjny Fibonacci jest wykładniczo wolny, wersja iteracyjna liniowa. Domyślny limit
  głębokości rekurencji to ~1000.
- `lambda x: x**2` to krótka funkcja anonimowa (np. `sorted(..., key=lambda p: p[1])`).

### Wyjątki (obsługa błędów)
```python
try:
    n = int(argv[1])
    if n < 1:
        raise ValueError        # sami zgłaszamy błąd
except (IndexError, ValueError):   # brak argumentu / to nie liczba
    exit(f"{argv[0]}: zły argument")
```
Typowe wyjątki: `ValueError` (zła wartość, np. `int("a")`), `IndexError` (indeks poza listą),
`KeyError` (brak klucza w dict), `TypeError` (zły typ, np. `"a" + 1`), `ZeroDivisionError`,
`FileNotFoundError`, `NameError` (nieznana nazwa).

### Wzorzec: test pierwszości (pytanie "pewniak")
```python
def is_prime(n):
    if n < 2:
        return False
    for d in range(2, int(n ** 0.5) + 1):
        if n % d == 0:
            return False
    return True         # PO pętli, nie w else wewnątrz pętli!
```

---

## 6. Sekwencje i iteracja

**Sekwencja** to uporządkowany ciąg elementów dostępnych przez indeks: `str`, `list`, `tuple`, `range`.
Wspólne: `len(s)`, `s[i]`, `s[a:b]`, `x in s`, `for x in s`, `s.index(x)`, `s.count(x)`,
`min`, `max`, `sorted`, `+` i `*` (oprócz range).

| | `list` | `tuple` | `str` | `range` |
|---|---|---|---|---|
| literał | `[1, 2]` | `(1, 2)`, `(1,)` | `"ab"` | `range(0, 5)` |
| mutowalny | **tak** | nie | nie | nie |
| elementy | dowolne | dowolne | znaki | int |

### list
`append(x)`, `insert(i, x)`, `pop()`, `pop(i)`, `remove(x)`, `sort()`, `reverse()`, `extend(lst)`,
`clear()`, `copy()`, `del lst[i]`, `lst[i] = x`.
- `lst.sort()` sortuje w miejscu i zwraca `None`; `sorted(lst)` zwraca nową listę.
- `b = a` **nie kopiuje** (dwie nazwy, jedna lista); kopia: `a.copy()` / `a[:]`.

### range
`range(stop)`, `range(start, stop)`, `range(start, stop, krok)`: **stop nie wchodzi**.
`range(5)` daje 0..4, `range(1, n+1)` daje 1..n, `range(10, 0, -1)` daje 10..1.

### Pętle
```python
for x in sekwencja:      # po elementach; działa dla str, list, tuple, range, dict, set, PLIKU
    ...
while warunek:           # dopóki warunek prawdziwy; pamiętaj, żeby go kiedyś zmienić!
    ...
```
- `break` wychodzi z pętli, `continue` przechodzi do następnej iteracji.
- `else` przy pętli wykonuje się, gdy pętla skończyła się **bez** `break`.
- `for` gdy wiesz, po czym iterujesz; `while` gdy nie wiesz, ile kroków (Collatz, zgadywanka,
  cyfry liczby).
- `enumerate(s, start=1)` daje pary (indeks, element); `zip(a, b)` iteruje po dwóch naraz;
  `reversed(s)`.
- Nie modyfikuj listy, po której właśnie iterujesz.

### List comprehension i generatory
```python
[x**2 for x in range(10)]                 # lista kwadratów
[w for w in slowa if len(w) > 3]          # z filtrem
sum(int(c) for c in "1234")               # generator: bez listy w pamięci → 10
{w: len(w) for w in slowa}                # dict comprehension
{w.lower() for w in slowa}                # set comprehension
```

Demonstracja: [sekwencje_demo.py](04_sekwencje_petle/sekwencje_demo.py).

---

## 7. Kolekcje

### dict: słownik (klucz → wartość)
- `d = {}` / `dict()`; `d[k] = v`; `d[k]` (KeyError, gdy brak); `d.get(k, domyślna)`;
  `k in d` (sprawdza **klucze**); `del d[k]`; `len(d)`.
- Iteracja: `for k in d`, `for k, v in d.items()`, `d.keys()`, `d.values()`.
- Klucze muszą być **hashowalne** (np. int, str lub tuple zawierający hashowalne elementy); wartości mogą być dowolne.
  Kolejność jest zachowana wg wstawiania (od Pythona 3.7).
- **Wzorzec zliczania (pewniak na kolokwium):**
```python
d = {}
for x in dane:
    if x in d:
        d[x] += 1
    else:
        d[x] = 1
# albo krócej: d[x] = d.get(x, 0) + 1
# albo: from collections import Counter; d = Counter(dane); d.most_common(10)
```
- Sortowanie wg wartości: `sorted(d.items(), key=lambda kv: kv[1], reverse=True)`.

### set: zbiór
- Unikalne elementy, **bez kolejności** i bez indeksowania. Pusty zbiór to `set()` (`{}` to pusty **dict**!).
- `s.add(x)`, `s.remove(x)` (KeyError), `s.discard(x)`, `x in s` (bardzo szybkie).
- Działania: `A | B` suma, `A & B` część wspólna, `A - B` różnica, `A ^ B` różnica symetryczna,
  `A <= B` podzbiór.
- Usuwanie duplikatów: `set(lista)`; unikalne posortowane: `sorted(set(lista))`.

| | list | tuple | set | dict |
|---|---|---|---|---|
| kolejność | tak | tak | **nie** | wstawiania |
| duplikaty | tak | tak | **nie** | klucze nie |
| mutowalny | tak | **nie** | tak | tak |
| dostęp | `[i]` | `[i]` | tylko `in` | `[klucz]` |

Programy: [licz_znaki.py](05_kolekcje/licz_znaki.py), [unikalne_slowa.py](05_kolekcje/unikalne_slowa.py),
[brakujace_liczby.py](05_kolekcje/brakujace_liczby.py), [kolekcje_demo.py](05_kolekcje/kolekcje_demo.py).

---

## 8. Wejście/wyjście i pliki

### Konsola
- `input("prompt")` **zawsze zwraca str**, więc liczbę trzeba przekonwertować: `int(input())`.
- `print(a, b, sep=" ", end="\n", file=sys.stdout)`; `print(*lista)` wypisuje elementy oddzielone spacją.
- `print(..., file=sys.stderr)` wypisuje komunikaty błędów (nie trafiają do `>` przekierowania).

### Argumenty wiersza poleceń
```python
import sys            # albo: from sys import argv, exit
sys.argv              # lista NAPISÓW: [nazwa_skryptu, arg1, arg2, ...]
sys.argv[1:]          # same argumenty
sys.exit("komunikat") # kończy program: wypisuje komunikat na stderr, kod wyjścia 1
sys.exit()            # kończy z kodem 0
```

### Pliki
```python
with open("plik.txt", "r", encoding="utf-8") as f:   # with sam zamyka plik
    for line in f:                 # linia po linii (z "\n" na końcu!)
        line = line.rstrip("\n")   # albo strip(), który usuwa też spacje i \r
```
| Tryb | Znaczenie |
|---|---|
| `"r"` | odczyt (domyślny); plik musi istnieć (inaczej FileNotFoundError) |
| `"w"` | zapis, **kasuje zawartość** albo tworzy plik |
| `"a"` | dopisywanie na końcu |
| `"x"` | utwórz; błąd, jeśli plik istnieje |
| `"b"` | binarny (`"rb"`, `"wb"`) |

Odczyt: `f.read()` daje cały plik jako str; `f.readline()` jedną linię; `f.readlines()` listę linii;
`for line in f` iteruje (najlepsze dla dużych plików); `f.read().split()` daje listę słów;
`f.read().splitlines()` listę linii bez `\n`.
Zapis: `f.write("tekst\n")` (sam **nie** dodaje `\n`), `print(x, file=f)`.
Po przeczytaniu do końca plik jest "wyczerpany": następne `read()` zwraca `""`, a `f.seek(0)`
wraca na początek.
Ścieżki są względne wobec **katalogu, z którego uruchamiasz** program, nie wobec położenia skryptu.

Programy: [najdluzsza_linia.py](06_pliki/najdluzsza_linia.py), [palindromy.py](06_pliki/palindromy.py),
[lustrzane_slowa.py](06_pliki/lustrzane_slowa.py), [losowe.py](06_pliki/losowe.py), [pliki_demo.py](06_pliki/pliki_demo.py).

### Moduły
`import random`, `import random as r`, `from sys import argv`. Przydatne: `sys`, `os`
(`os.path.exists`, `os.path.getsize`), `random` (`randint(a,b)` z oboma końcami włącznie,
`random()`, `choice`, `shuffle`, `seed`), `math` (`sqrt`, `pi`, `floor`), `string`,
`collections.Counter`.

---

## 9. Typowe błędy

Wszystkie poniższe pojawiły się w Twoim kodzie z zajęć, więc warto je znać:

1. **`return True` wewnątrz pętli** (w `else`): funkcja kończy się po pierwszej iteracji.
   `return True` ma stać *po* pętli.
2. **`n ** 0.2` zamiast `n ** 0.5`**: pierwiastek kwadratowy to potęga 0.5.
3. **Przesłanianie wbudowanych nazw**: `list = []`, `str = sys.argv[1:]`, `bytes = ...`.
   Potem `list.append(...)` albo `str(5)` przestają działać.
4. **`counters = 1` zamiast `counters[char] = 1`**: nadpisujesz cały słownik liczbą.
5. **`d[x] += 1` bez inicjalizacji**: KeyError. Najpierw `if x in d`, albo `d.get(x, 0)`.
6. **`read(f)` zamiast `f.read()`**: `read` to metoda obiektu pliku.
7. **Iterowanie po obiekcie pliku daje linie, nie znaki**: `Counter(open(...))` liczy linie.
8. **Zagnieżdżona pętla po tym samym pliku**: wewnętrzna wyczerpuje plik.
9. **`int(lista)`**: `argv[1:]` to lista; konwertuj element: `int(argv[1])`.
10. **Złe wcięcie `except`**: musi być na tym samym poziomie co `try`.
11. **`if wiek > 25 ... else`**: `else` nieosiągalne, bo warunki już pokryły wszystko.
12. **Ta sama nazwa dla zmiennej i funkcji** (`wiek = input()` i `def wiek(x)`): druga nadpisuje pierwszą.
13. **Ścieżki absolutne z serwera** (`/dmj/2026/...`): na innym komputerze nie zadziałają.
14. **`input()` zwraca str**: `input() + 1` daje TypeError.
15. **`range(1, n)` zamiast `range(1, n+1)`**: stop nie wchodzi (silnia bez ostatniego czynnika).
16. **Zmienna w komunikacie błędu, która może nie istnieć**: `exit(f"{nx} ...")`, gdy `int(j)` się nie
    udało, więc `nx` nie zostało przypisane (używaj oryginalnego `j`).
17. **`if d[pint] == 1: ... elif == 0`** jako "przełącznik": duplikaty psują wynik; użyj `set`.

---

## 10. Ściąga na ostatnią chwilę

Poniższy przykład uruchom z dwoma argumentami: liczbą i ścieżką do pliku, np.
`python3 skrypt.py 123 dane/ulysses.txt`.

```python
#! /usr/bin/env python3
import sys, string
from collections import Counter

# Argumenty z walidacją
try:
    n = int(sys.argv[1])
except (IndexError, ValueError):
    sys.exit(f"{sys.argv[0]}: podaj liczbę")

# Plik → słowa (osobny przykład: podaj nazwę pliku jako drugi argument)
with open(sys.argv[2], encoding="utf-8") as f:
    slowa = [w.strip(string.punctuation).lower() for w in f.read().split()]
slowa = [w for w in slowa if w.isalpha()]

# Zliczanie
licz = Counter(slowa)
for w, c in licz.most_common(10):
    print(f"{w}: {c}")

# Unikalne posortowane
for w in sorted(set(slowa)):
    print(w)

# Najdłuższe
najdl = max((len(w) for w in slowa), default=0)
print([w for w in set(slowa) if len(w) == najdl])

# Cyfry liczby: abs zapobiega nieskończonej pętli dla n < 0
n = abs(n)
while n:
    cyfra, n = n % 10, n // 10
```

