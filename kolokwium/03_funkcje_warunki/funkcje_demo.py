#! /usr/bin/env python3
# Demonstracja: funkcje (parametry, wartości domyślne, return, zasięg) i warunki.


def przywitaj(imie, powitanie="Cześć"):     # parametr z wartością domyślną
    return f"{powitanie}, {imie}!"


print(przywitaj("Ola"))                     # Cześć, Ola!
print(przywitaj("Ola", "Dzień dobry"))      # argument pozycyjny
print(przywitaj(powitanie="Hej", imie="Jan"))   # argumenty nazwane, kolejność dowolna


def bez_return(x):
    x * 2                                   # wynik jest wyliczony i wyrzucony


print(bez_return(5))                        # None: funkcja bez return zwraca None


def min_max(lista):
    return min(lista), max(lista)           # zwraca krotkę (tuple)


mn, mx = min_max([4, 1, 9])                 # rozpakowanie krotki
print(mn, mx)                               # 1 9

# ---------- zasięg zmiennych (scope) ----------
licznik = 0


def zwieksz():
    licznik = 100       # to NOWA zmienna lokalna, globalna się nie zmienia
    return licznik


zwieksz()
print(licznik)                              # 0

# ---------- funkcja jako wartość, lambda ----------
kwadrat = lambda x: x ** 2                  # funkcja anonimowa
print(kwadrat(4))                           # 16
print(sorted(["bbb", "a", "cc"], key=len))  # ['a', 'cc', 'bbb']: sortowanie po długości

# ---------- warunki ----------
x = 7
if x % 2 == 0:
    print("parzysta")
else:
    print("nieparzysta")

opis = "duża" if x > 5 else "mała"          # wyrażenie warunkowe (ternary)
print(opis)

if 0 < x < 10 and x != 5:                   # łańcuch porównań + and
    print("cyfra różna od 5")

lista = []
if not lista:                               # pusta lista jest "fałszywa"
    print("lista pusta")

# match (Python 3.10+): dopasowanie wzorców, alternatywa dla długiego if/elif
komenda = "stop"
match komenda:
    case "start":
        print("startuję")
    case "stop" | "koniec":
        print("zatrzymuję")
    case _:
        print("nieznana komenda")
