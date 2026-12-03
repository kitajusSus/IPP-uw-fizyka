#! /usr/bin/env python3
# Na podstawie: zajecia8/zadanie1_sets.py, Python/zajecia27_11.py
# Zadanie: lista unikalnych słów z pliku, jedno na linię. Słowo to ciąg niebiałych
# znaków, obcięty z interpunkcji, złożony tylko z liter.
# Użycie: python3 unikalne_slowa.py [plik] | head

import sys
import string
from collections import Counter
from pathlib import Path

DOMYSLNY = Path(__file__).parent.parent / "dane" / "ulysses.txt"
sciezka = sys.argv[1] if len(sys.argv) > 1 else DOMYSLNY

unikalne = set()                    # pusty zbiór: set(), bo {} to pusty SŁOWNIK!
wszystkie = []
with open(sciezka, encoding="utf-8") as f:
    for line in f:
        for slowo in line.split():                  # split() bez argumentu: po białych znakach
            slowo = slowo.strip(string.punctuation).lower()
            if slowo.isalpha():                     # tylko litery, odrzuca "", "1904", "co-op"
                unikalne.add(slowo)
                wszystkie.append(slowo)

for slowo in sorted(unikalne):      # zbiór nie ma kolejności, więc sortujemy
    print(slowo)

# Podsumowanie na stderr, żeby nie mieszało się z listą słów (możesz zrobić > plik.txt)
print(f"\nSłów łącznie: {len(wszystkie)}, unikalnych: {len(unikalne)}", file=sys.stderr)
print("Najczęstsze:", Counter(wszystkie).most_common(5), file=sys.stderr)
