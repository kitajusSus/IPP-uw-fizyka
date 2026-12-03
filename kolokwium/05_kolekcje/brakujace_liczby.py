#! /usr/bin/env python3
# Na podstawie: Python/zajeci27_11_numbers.py, zajecia8/docs.md
# Zadanie: mamy plik z liczbami całkowitymi (jedna na linię). Wypisz rosnąco te liczby
# z zakresu [min, max] pliku, których w pliku BRAKUJE.
# Użycie: python3 brakujace_liczby.py [plik]

import sys
from pathlib import Path

DOMYSLNY = Path(__file__).parent.parent / "dane" / "numbers.txt"
sciezka = sys.argv[1] if len(sys.argv) > 1 else DOMYSLNY

with open(sciezka) as f:
    liczby = {int(linia) for linia in f if linia.strip()}   # set comprehension, pomija puste linie

zakres = set(range(min(liczby), max(liczby) + 1))
brakujace = sorted(zakres - liczby)     # różnica zbiorów

print(f"Zakres: {min(liczby)}..{max(liczby)}, różnych liczb w pliku: {len(liczby)}")
print("Brakujące:", *brakujace)          # * rozpakowuje listę na osobne argumenty print

# Uwaga do oryginału: tam słownik "przełączał" 1 <-> 0 przy każdym wystąpieniu,
# więc liczba występująca 2 razy była błędnie uznawana za brakującą.
