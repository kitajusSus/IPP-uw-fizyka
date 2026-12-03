#! /usr/bin/env python3
# Na podstawie: Python/zajecia20_11palindroms.py
# Zadanie: znajdź w pliku słowa będące palindromami o długości co najmniej MIN znaków.
# Plik może mieć jedno słowo na linię (np. /usr/share/dict/words) albo być zwykłym tekstem.
# Użycie: python3 palindromy.py [plik] [min_dlugosc]

import string
import sys
from pathlib import Path

DOMYSLNY = Path(__file__).parent.parent / "dane" / "ulysses.txt"
sciezka = sys.argv[1] if len(sys.argv) > 1 else DOMYSLNY
MIN = int(sys.argv[2]) if len(sys.argv) > 2 else 5

znalezione = set()
with open(sciezka, encoding="utf-8") as f:
    for line in f:
        for w in line.split():
            w = w.strip(string.punctuation).lower()
            # najtańszy warunek najpierw (and jest leniwy: dalej nie liczy, gdy już False)
            if len(w) >= MIN and w.isalpha() and w == w[::-1]:
                znalezione.add(w)

for w in sorted(znalezione):
    print(w)
