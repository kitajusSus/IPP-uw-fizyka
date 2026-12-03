#! /usr/bin/env python3
# Na podstawie: Python/zajecia30_10_factoring.py
# Temat: rozkład na czynniki pierwsze: pętla while + dzielenie
# Użycie: python3 rozklad.py 360 97 1001


from sys import argv


def czynniki(n: int) -> list[int]:
    wynik = []
    d = 2
    while d * d <= n:           # dzielniki sprawdzamy do sqrt(n)
        while n % d == 0:       # dziel, dopóki się da (np. 8 = 2*2*2)
            wynik.append(d)
            n //= d
        d += 1
    if n > 1:                   # to, co zostało, jest liczbą pierwszą
        wynik.append(n)
    return wynik


for arg in argv[1:]:
    try:
        n = int(arg)
    except ValueError:
        continue
    if n < 2:
        print(f"{n}: podaj liczbę całkowitą większą od 1")
        continue
    print(f"{n} = {' * '.join(str(c) for c in czynniki(n))}")
