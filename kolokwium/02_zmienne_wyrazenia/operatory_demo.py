#! /usr/bin/env python3
# Demonstracja: literały, typy, operatory arytmetyczne i logiczne.
# Uruchom i porównaj wyniki z komentarzami. Na kolokwium często pytają "co wypisze?".

# ---------- literały i typy ----------
print(type(42))          # <class 'int'>    literał całkowity
print(type(3.14))        # <class 'float'>  literał zmiennoprzecinkowy
print(type(2e3))         # <class 'float'>  2e3 = 2000.0
print(type("tekst"))     # <class 'str'>
print(type(True))        # <class 'bool'>
print(type(None))        # <class 'NoneType'>
print(type(1 + 2j))      # <class 'complex'>
print(0b101, 0o17, 0xFF) # 5 15 255: literały dwójkowy, ósemkowy, szesnastkowy
print(1_000_000)         # 1000000: podkreślniki dla czytelności

# ---------- konwersje ----------
print(int("12") + 1)     # 13
print(str(12) + "1")     # 121, bo to napisy
print(int(3.99))         # 3, obcina w stronę zera (nie zaokrągla!)
print(round(3.5), round(2.5))  # 4 2, zaokrąglanie bankierskie (do parzystej)
print(float("2.5"))      # 2.5
print(bool(0), bool(""), bool([]), bool("0"))  # False False False True

# ---------- arytmetyka ----------
print(7 / 2)             # 3.5   zwykłe dzielenie, ZAWSZE float
print(7 // 2)            # 3     dzielenie całkowite (floor)
print(-7 // 2)           # -4    floor zaokrągla W DÓŁ, nie do zera!
print(7 % 2)             # 1     reszta
print(-7 % 2)            # 1     wynik ma znak dzielnika
print(2 ** 10)           # 1024  potęga
print(2 ** 0.5)          # 1.414...  pierwiastek
print(2 + 3 * 4)         # 14    kolejność: ** potem * / // % potem + -
print(-2 ** 2)           # -4    ** wiąże mocniej niż minus jednoargumentowy
print(0.1 + 0.2 == 0.3)  # False: błąd zaokrągleń float!
print(abs(-5), max(3, 9, 1), min(3, 9, 1))  # 5 9 1

# ---------- przypisania ----------
x = 10
x += 5                   # to samo co x = x + 5
x //= 2                  # x = x // 2  ->  7
a, b = 1, 2              # przypisanie wielokrotne
a, b = b, a              # zamiana wartości bez zmiennej pomocniczej
print(x, a, b)           # 7 2 1

# ---------- porównania i logika ----------
i = 3
print(i == 3, i != 3)    # True False   (== porównuje, = przypisuje!)
print(1 < i < 18)        # True: porównania łańcuchowe
print(True and False, True or False, not True)  # False True False
print(0 or "domyślna")   # 'domyślna': or zwraca pierwszy "prawdziwy" operand
print(5 and 0)           # 0: and zwraca pierwszy "fałszywy" (albo ostatni)
print("a" < "b", "Z" < "a", "10" < "9")  # True True True: porównanie leksykograficzne!
