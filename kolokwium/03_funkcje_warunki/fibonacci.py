#! /usr/bin/env python3
# Na podstawie: Python/zajecia06_11_fibo.py, zajecia6/zadanie2_fibo.py
# Temat: rekurencja a iteracja, F(0)=0, F(1)=1, F(n)=F(n-1)+F(n-2)
# Użycie: python3 fibonacci.py 10 20


from sys import argv


def fibo_r(n: int) -> int:
    """Rekurencyjnie: proste, ale WOLNE (liczy te same wartości wiele razy, ~2^n wywołań)."""
    if n <= 1:
        return n
    return fibo_r(n - 1) + fibo_r(n - 2)


def fibo_i(n: int) -> int:
    """Iteracyjnie: szybkie, pamięta tylko dwie ostatnie liczby."""
    a, b = 0, 1                 # a = F(0), b = F(1)
    for _ in range(n):          # _ = zmienna, której nie używamy
        a, b = b, a + b         # równoczesne przypisanie
    return a


for arg in argv[1:]:
    try:
        n = int(arg)
        if n < 0:
            raise ValueError
    except ValueError:
        raise SystemExit(f"{arg}: podaj nieujemną liczbę całkowitą")
    print(f"F({n}) = {fibo_i(n)}", end="")
    if n <= 25:                 # rekurencja dla dużych n trwa bardzo długo
        print(f"  (rekurencyjnie: {fibo_r(n)})", end="")
    print()

print("Pierwsze 10:", [fibo_i(k) for k in range(10)])   # list comprehension
