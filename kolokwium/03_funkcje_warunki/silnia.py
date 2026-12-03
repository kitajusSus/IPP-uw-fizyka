#! /usr/bin/env python3
# Na podstawie: Python/zajecia06_11.py, zajecia6/zadanie1_zaj6.py
# Temat: rekurencja a iteracja
# Użycie: python3 silnia.py 0 5 10


from sys import argv, exit


def factorial_r(n: int) -> int:
    """Rekurencyjnie: n! = n * (n-1)!, warunek stopu: 0! = 1! = 1"""
    if n <= 1:
        return 1
    return n * factorial_r(n - 1)


def factorial_i(n: int) -> int:
    """Iteracyjnie: mnożymy 1 * 2 * ... * n"""
    wynik = 1
    for i in range(2, n + 1):  # range(a, b) daje a..b-1, stąd n + 1
        wynik *= i
    return wynik


for arg in argv[1:]:
    try:
        n = int(arg)
        if n < 0:
            raise ValueError
    except ValueError:
        exit(f"{arg} nie jest nieujemną liczbą całkowitą")
    assert factorial_r(n) == factorial_i(n)  # obie wersje muszą dać to samo
    print(f"{n}! = {factorial_i(n)}")
