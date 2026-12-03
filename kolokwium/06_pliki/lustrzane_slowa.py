#! /usr/bin/env python3
# Na podstawie: Python/zajecia20_11mirrorwords.py (oryginał nie działał), zajecia8/docs.md
# Zadanie: znajdź pary "słów lustrzanych": każde jest odwróceniem drugiego, ale NIE są
# palindromami (np. "stressed" i "desserts"). Pomiń słowa z nie-literami, ignoruj wielkość
# liter, każdą parę wypisz raz, wymagaj minimalnej długości.
# Użycie: python3 lustrzane_slowa.py [plik] [min_dlugosc]

import sys
import string
from pathlib import Path

DOMYSLNY = Path(__file__).parent.parent / "dane" / "ulysses.txt"
sciezka = sys.argv[1] if len(sys.argv) > 1 else DOMYSLNY
MIN = int(sys.argv[2]) if len(sys.argv) > 2 else 4

slowa = set()
with open(sciezka, encoding="utf-8") as f:
    for line in f:
        for w in line.split():
            w = w.strip(string.punctuation).lower()
            if len(w) >= MIN and w.isalpha():
                slowa.add(w)

pary = set()
for w in slowa:
    odw = w[::-1]
    if odw != w and odw in slowa:          # "in" na zbiorze jest bardzo szybkie
        pary.add(tuple(sorted((w, odw))))  # sortujemy parę, żeby (a,b) i (b,a) były tym samym

for a, b in sorted(pary):
    print(a, b)
