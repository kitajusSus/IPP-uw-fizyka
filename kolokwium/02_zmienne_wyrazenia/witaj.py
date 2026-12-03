#! /usr/bin/env python3
# Na podstawie: IPP-uw-fizyka/witaj.py
# Temat: input/print, zmienne, napisy (str)

imie = input("Witaj, jak się nazywasz? ")   # input() ZAWSZE zwraca str

# Trzy sposoby wypisania tego samego:
print("Siema,", imie, "!")              # print dzieli argumenty spacją (sep=" ")
print("Siema, " + imie + "!")           # konkatenacja: łączenie napisów przez +
print(f"Siema, {imie}! Twoje imię ma {len(imie)} liter.")   # f-string
