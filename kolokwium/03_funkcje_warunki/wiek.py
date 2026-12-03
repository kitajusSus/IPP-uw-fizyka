#! /usr/bin/env python3
# Na podstawie: zajecia3/task1.py, Python/zajecia16_10.py, zajecia16_10_v2.py
# Temat: sys.argv, if/elif/else, funkcje, try/except
# Użycie: python3 wiek.py 0 12 20 40 abc 130

import sys


def kategoria(wiek: int) -> str:
    """Zwraca kategorię wiekową. Warunki sprawdzane są PO KOLEI:
    wykona się pierwsza gałąź, której warunek jest prawdziwy."""
    if wiek < 0:
        return "nie możesz istnieć"
    elif wiek <= 1:
        return "niemowlę"
    elif wiek < 18:
        return "dziecko"
    elif wiek < 120:
        return "dorosły"
    else:                       # wszystko, czego nie złapały wcześniejsze warunki
        return "ludzie tak długo nie żyją"


print(sys.argv)                 # lista: [nazwa_skryptu, arg1, arg2, ...], same str!
print(", ".join(sys.argv))      # join skleja listę napisów

for arg in sys.argv[1:]:        # [1:] pomija nazwę skryptu
    try:
        wiek = int(arg)         # int("abc") rzuca ValueError
    except ValueError:
        print(f"{arg!r}: to nie jest liczba całkowita")
        continue                # przejdź do następnego argumentu
    print(f"{wiek}: {kategoria(wiek)}")
