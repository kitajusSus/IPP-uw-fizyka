#! /usr/bin/env python3
# Na podstawie: zajecia5/primes.py, zajecia5/factorial.py, Python/zajecia30.10.py, zajecia30pa.py
# Temat: funkcja zwracająca bool, pętla z wczesnym return, walidacja argumentów
# Użycie: python3 pierwsza.py 97

from sys import argv, exit


def is_prime(n: int) -> bool:
    if n < 2:                   # 0 i 1 NIE są pierwsze
        return False
    for d in range(2, int(n ** 0.5) + 1):   # wystarczy sprawdzić dzielniki do sqrt(n)
        if n % d == 0:
            return False        # znaleziony dzielnik, więc koniec
    return True                 # UWAGA: dopiero PO pętli! (częsty błąd: return True w else w pętli)


try:
    number = int(argv[1])       # IndexError, gdy brak argumentu; ValueError, gdy to nie liczba
    if number < 1:
        raise ValueError        # sami zgłaszamy błąd dla złych wartości
except (IndexError, ValueError):
    exit(f"{argv[0]}: niepoprawny argument")   # exit z napisem: wypisuje go na stderr, kod wyjścia 1

print(f"{number} is {'not ' if not is_prime(number) else ''}prime")
