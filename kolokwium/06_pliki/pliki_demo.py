#! /usr/bin/env python3
# Demonstracja: wejście/wyjście i obsługa plików.
# Uruchom w tym katalogu: python3 pliki_demo.py

import os
import sys
import tempfile
from pathlib import Path

# Osobny katalog tymczasowy chroni istniejące pliki o tej samej nazwie.
tmp = tempfile.TemporaryDirectory()
przyklad = Path(tmp.name) / "przyklad.txt"

# ---------- print ----------
print("a", "b", "c")  # a b c
print("a", "b", "c", sep="-")  # a-b-c
print("bez nowej linii", end=" | ")
print("dalej")
print("błąd!", file=sys.stderr)  # standardowe wyjście błędów
print(*[1, 2, 3])  # 1 2 3: rozpakowanie listy

# ---------- zapis ----------
# Tryby: "r" odczyt (domyślny), "w" zapis (NADPISUJE/tworzy), "a" dopisywanie,
#        "x" tworzy, błąd jeśli istnieje, "b" binarny (np. "rb"), "+" odczyt i zapis
with open(przyklad, "w", encoding="utf-8") as f:
    f.write("pierwsza linia\n")
    f.write("druga linia\n")
    f.writelines(["trzecia\n", "czwarta\n"])
    print("piąta", file=f)  # print też umie pisać do pliku

with open(przyklad, "a", encoding="utf-8") as f:
    f.write("dopisana na końcu\n")

# ---------- odczyt: 4 sposoby ----------
with open(przyklad, encoding="utf-8") as f:
    cale = f.read()  # 1) wszystko jako JEDEN str
print(repr(cale[:30]))

with open(przyklad, encoding="utf-8") as f:
    linie = f.readlines()  # 2) lista linii, każda z "\n" na końcu
print(linie[:2])

with open(przyklad, encoding="utf-8") as f:
    pierwsza = f.readline()  # 3) jedna linia
    druga = f.readline()  #    kolejne wywołanie czyta następną
print(repr(pierwsza), repr(druga))

with open(przyklad, encoding="utf-8") as f:
    for nr, linia in enumerate(f, 1):  # 4) iteracja: najlepsza dla dużych plików
        print(nr, linia.rstrip("\n"))

linie_bez_n = open(przyklad).read().splitlines()  # lista linii BEZ "\n"
print(linie_bez_n)

# ---------- pozycja w pliku ----------
f = open(przyklad)  # bez with trzeba pamiętać o close()
f.read()  # przeczytaliśmy do końca
print(repr(f.read()))  # '': plik "wyczerpany"
f.seek(0)  # wróć na początek (jak w zajecia20_11.py)
print(repr(f.readline()))
f.close()

# ---------- obsługa błędów przy plikach ----------
try:
    with open("nie_istnieje.txt") as f:
        pass
except FileNotFoundError as e:
    print("Błąd:", e)

print(os.path.exists(przyklad), os.path.getsize(przyklad), "bajtów")
tmp.cleanup()  # usuwamy katalog tymczasowy i jego zawartość

# ---------- czytanie ze standardowego wejścia ----------
# Odkomentuj i uruchom:  echo -e "1\n2\n3" | python3 pliki_demo.py
for linia in sys.stdin:
    print("wczytano:", linia.strip())

# Uwaga o kodowaniu: plik Python/Ulysses.txt miał BOM i końce linii CRLF (Windows).
# encoding="utf-8-sig" usuwa BOM; strip() usuwa też "\r".
