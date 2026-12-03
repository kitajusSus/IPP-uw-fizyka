#! /usr/bin/env python3
# Na podstawie: Python/zajecia20_11.py, zajecia7/plik2.py
# Zadanie: znajdź najdłuższą linię (albo linie, jeśli kilka ma tę samą długość) w pliku.
# Użycie: python3 najdluzsza_linia.py [plik]

import sys
from pathlib import Path

DOMYSLNY = Path(__file__).parent.parent / "dane" / "ulysses.txt"
sciezka = sys.argv[1] if len(sys.argv) > 1 else DOMYSLNY

najdluzsza = 0
linie = []                          # nie nazywaj zmiennej "list": przesłonisz typ wbudowany!
with open(sciezka, encoding="utf-8") as f:          # with sam zamknie plik
    for nr, line in enumerate(f, start=1):          # plik iteruje się LINIA PO LINII
        line = line.rstrip("\n")    # każda linia kończy się znakiem nowej linii
        if len(line) > najdluzsza:
            najdluzsza = len(line)
            linie = [(nr, line)]    # nowy rekord: zaczynamy listę od nowa
        elif len(line) == najdluzsza:
            linie.append((nr, line))

print(f"Najdłuższa linia ma {najdluzsza} znaków:")
for nr, line in linie:
    print(f"  linia {nr}: {line}")
