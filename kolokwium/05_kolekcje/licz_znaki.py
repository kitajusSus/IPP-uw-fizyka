#! /usr/bin/env python3
# Na podstawie: zajecia6/odyseusz.py, zajecia7/zajecia7.py, Python/zajecia0611dic.py
# Temat: słownik (dict) jako licznik; collections.Counter
# Użycie: python3 licz_znaki.py [plik]   (domyślnie ../dane/ulysses.txt)

import sys
from collections import Counter
from pathlib import Path

DOMYSLNY = Path(__file__).parent.parent / "dane" / "ulysses.txt"


def count_chars(text: str) -> dict:
    """Ręcznie: klasyczny wzorzec zliczania w słowniku."""
    counters = {}
    for char in text:
        if char in counters:
            counters[char] += 1
        else:
            counters[char] = 1      # w oryginale był błąd: counters = 1
    return counters


def count_chars_get(text: str) -> dict:
    """To samo krócej: dict.get(klucz, wartość_domyślna)."""
    d = {}
    for char in text:
        d[char] = d.get(char, 0) + 1
    return d


sciezka = sys.argv[1] if len(sys.argv) > 1 else DOMYSLNY
with open(sciezka, encoding="utf-8") as f:
    tekst = f.read()                # cały plik jako JEDEN napis (iterowanie po f dałoby linie!)

d1 = count_chars(tekst)
d2 = count_chars_get(tekst)
c = Counter(tekst)                  # Counter to podklasa dict
assert d1 == d2 == c

print("Różnych znaków:", len(d1))
print("10 najczęstszych (Counter.most_common):")
for char, count in c.most_common(10):
    print(f"  {char!r}: {count}")   # !r = repr, widać '\n' i ' '

print("10 najczęstszych liter (sortowanie słownika ręcznie):")
litery = {k: v for k, v in d1.items() if k.isalpha()}       # dict comprehension
for char, count in sorted(litery.items(), key=lambda para: para[1], reverse=True)[:10]:
    print(f"  {char}: {count}")
