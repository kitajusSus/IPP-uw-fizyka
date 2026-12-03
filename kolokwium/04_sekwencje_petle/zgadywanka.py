#! /usr/bin/env python3
# Na podstawie: Python/zajecia23_10_v2.py
# Temat: pętla while True + break, input, moduł random
# Użycie: python3 zgadywanka.py


import random

sekret = random.randint(0, 100)     # losowa liczba z [0, 100], OBA końce włącznie
proby = 0

while True:                         # pętla nieskończona, wychodzimy przez break
    tekst = input("Zgadnij liczbę (0-100): ").strip()
    if not tekst.isdigit():
        print(f"{tekst!r} to nie jest liczba naturalna")
        continue                    # wróć na początek pętli
    proby += 1
    n = int(tekst)
    if n == sekret:
        print(f"Zgadłeś w {proby} próbach!")
        break                       # wyjście z pętli
    elif n > sekret:
        print("Szukana liczba jest mniejsza")
    else:
        print("Szukana liczba jest większa")
