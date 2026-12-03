#! /usr/bin/env python3
# Demonstracja: kolekcje: dict, set (i przypomnienie list/tuple).

# ================= dict: klucz -> wartość =================
oceny = {"Ala": 5, "Bartek": 3}
oceny["Celina"] = 4             # dodanie / nadpisanie
print(oceny["Ala"])             # 5
# print(oceny["Zenek"])         # KeyError!
print(oceny.get("Zenek"))       # None: bezpieczny odczyt
print(oceny.get("Zenek", 0))    # 0: wartość domyślna
print("Ala" in oceny)           # True: sprawdza KLUCZE
del oceny["Bartek"]             # usunięcie
print(len(oceny), oceny)

for imie in oceny:                      # iteracja po kluczach
    print(imie)
for imie, ocena in oceny.items():       # pary (klucz, wartość)
    print(imie, ocena)
print(list(oceny.keys()), list(oceny.values()))

print(dict(sorted(oceny.items())))      # słownik posortowany po kluczach
print(max(oceny, key=oceny.get))        # klucz z największą wartością -> 'Ala'

kwadraty = {n: n ** 2 for n in range(5)}    # dict comprehension
print(kwadraty)                             # {0: 0, 1: 1, 2: 4, 3: 9, 4: 16}

# Klucze muszą być niemutowalne (hashowalne): int, str, tuple: tak; list: NIE
punkty = {(0, 0): "start", (1, 2): "skarb"}
print(punkty[(1, 2)])

# Grupowanie: słowa według pierwszej litery
grupy = {}
for slowo in ["ala", "as", "kot", "ala", "pies"]:
    grupy.setdefault(slowo[0], []).append(slowo)
print(grupy)                            # {'a': ['ala', 'as', 'ala'], 'k': ['kot'], 'p': ['pies']}

# ================= set: zbiór unikalnych elementów, bez kolejności =================
s = {3, 1, 2, 3, 1}
print(s)                        # {1, 2, 3}: duplikaty znikają
pusty = set()                   # NIE {} (to pusty dict)
s.add(10)
s.discard(99)                   # usuń, jeśli jest (remove rzuciłoby KeyError)
print(2 in s)                   # True, i to bardzo szybkie (w liście wolniej)

A, B = {1, 2, 3, 4}, {3, 4, 5}
print(A | B)                    # suma          {1, 2, 3, 4, 5}
print(A & B)                    # część wspólna {3, 4}
print(A - B)                    # różnica       {1, 2}
print(A ^ B)                    # różnica symetryczna {1, 2, 5}
print({1, 2} <= A)              # podzbiór: True

print(len(set("mississippi")))  # 4: ile różnych liter
print(sorted(set([5, 3, 5, 1])))  # [1, 3, 5]: unikalne i posortowane

# ================= podsumowanie =================
# typ    | literał      | mutowalny | kolejność | duplikaty | dostęp
# list   | [1, 2]       | tak       | tak       | tak       | indeks
# tuple  | (1, 2)       | nie       | tak       | tak       | indeks
# str    | "ab"         | nie       | tak       | tak       | indeks
# set    | {1, 2}       | tak       | NIE       | nie       | tylko "in"
# dict   | {"a": 1}     | tak       | wstawiania| klucze nie| klucz
