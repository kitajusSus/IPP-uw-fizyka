#! /usr/bin/env python3
# Demonstracja: operacje na napisach (str). Napisy są NIEMUTOWALNE (immutable).

s = "  Jeden Dwa Trzy  "      # (z zajecia7.py)

# ---------- indeksowanie i wycinki (slicing) ----------
t = "Python"
print(t[0], t[-1])        # P n        indeks od 0, ujemny liczy od końca
print(t[1:4])             # yth        [start:stop], stop NIE wchodzi
print(t[:2], t[2:])       # Py thon
print(t[::2])             # Pto        co drugi znak
print(t[::-1])            # nohtyP     odwrócenie! (palindromy)
print(len(t))             # 6
# t[0] = "J"              # TypeError: str nie da się zmienić
t2 = "J" + t[1:]          # tworzymy NOWY napis
print(t2)                 # Jython

# ---------- operatory ----------
print("ab" + "cd")        # abcd       konkatenacja
print("ab" * 3)           # ababab     powtórzenie (np. print("*" * 60))
print("th" in t)          # True       czy zawiera podnapis

# ---------- metody (każda zwraca NOWY napis) ----------
print(repr(s.strip()))    # 'Jeden Dwa Trzy'   usuwa białe znaki z obu końców
print(repr("abc\n".strip("\n")))  # 'abc'      usuwa podane znaki
print(s.lower(), s.upper())
print(s.split())          # ['Jeden', 'Dwa', 'Trzy']   dzieli po białych znakach
print("a,b,,c".split(","))  # ['a', 'b', '', 'c']
print(", ".join(["a", "b", "c"]))   # a, b, c    join skleja listę napisów
print("".join(["a", "b", "c"]))     # abc
print("ala ma kota".replace("a", "A"))  # AlA mA kotA
print("banan".count("an"), "banan".find("n"), "banan".find("x"))  # 2 2 -1
print("Ala".startswith("A"), "plik.py".endswith(".py"))  # True True
print("123".isdigit(), "-5".isdigit(), "abc".isalpha(), "Ab1".isalnum())  # True False True True
print("ala".capitalize(), "ala ma".title())  # Ala Ala Ma

# ---------- formatowanie ----------
x, pi = 7, 3.14159
print(f"x = {x}, pi = {pi:.2f}")     # pi = 3.14  (2 miejsca po przecinku)
print(f"[{x:5}] [{x:<5}] [{x:05}]")  # wyrównanie/szerokość
print(f"{'not ' if x % 2 else ''}even")   # wyrażenie warunkowe w f-stringu
print(repr("a\tb"), "a\tb")          # repr pokazuje znaki specjalne

# ---------- znaki i kody ----------
print(ord("A"), chr(66))  # 65 B
import string
print(string.punctuation)  # !"#$%&'()*+,-./:;<=>?@[\]^_`{|}~
print(string.ascii_lowercase)
