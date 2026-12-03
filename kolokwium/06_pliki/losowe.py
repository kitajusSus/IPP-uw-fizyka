#! /usr/bin/env python3
# Na podstawie: zajecia5/zadanie1.py (liczby losowe, histogram)
# Temat: moduł random, zapis do pliku, opcjonalnie matplotlib
# Użycie: python3 losowe.py

import random
from collections import Counter

random.seed(5)          # ziarno: przy tym samym seed zawsze te same "losowe" liczby
liczby = [random.randint(1, 10) for _ in range(1000)]   # randint(a, b): a..b WŁĄCZNIE

# Zapis do pliku: tryb "w" nadpisuje, "a" dopisuje
with open("losowe.txt", "w") as f:
    for x in liczby:
        f.write(f"{x}\n")           # write NIE dodaje "\n" sam
    # alternatywa: print(x, file=f)

# Odczyt i "histogram" tekstowy
with open("losowe.txt") as f:
    wczytane = [int(linia) for linia in f]

licznik = Counter(wczytane)
for wartosc in sorted(licznik):
    print(f"{wartosc:2}: {'#' * (licznik[wartosc] // 5)} {licznik[wartosc]}")

# Inne przydatne funkcje random:
print(random.random())               # float z [0, 1)
print(random.choice(["a", "b", "c"]))
print(random.randrange(0, 100, 10))  # jak range: 100 NIE wchodzi
talia = list(range(10))
random.shuffle(talia)                # tasuje W MIEJSCU
print(talia, random.sample(talia, 3))

# Wykres graficzny (jeśli masz matplotlib). Oryginał wywoływał hist() ze złymi argumentami
# i nie miał show().
try:
    import matplotlib.pyplot as plt
    plt.hist(wczytane, bins=range(1, 12))
    plt.title("Histogram liczb losowych")
    plt.savefig("histogram.png")     # albo plt.show(), żeby otworzyć okno
    print("Zapisano histogram.png")
except ImportError:
    print("(brak matplotlib, pomijam wykres)")
