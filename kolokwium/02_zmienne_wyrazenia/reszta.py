#! /usr/bin/env python3
# Na podstawie: IPP-uw-fizyka/remainder.py
# Temat: konwersja typów, operator % (reszta z dzielenia)

liczba = int(input("Jaką liczbę dzielimy? "))   # str -> int; dla "abc" poleci ValueError
DZIELNIK = 7          # "stała": w Pythonie to tylko konwencja (WIELKIE_LITERY)

reszta = liczba % DZIELNIK        # modulo
iloraz = liczba // DZIELNIK       # dzielenie całkowite (zaokrągla w dół!)

print(f"{liczba} / {DZIELNIK} = {iloraz}, reszta {reszta}")
print(f"Sprawdzenie: {iloraz} * {DZIELNIK} + {reszta} = {iloraz * DZIELNIK + reszta}")
