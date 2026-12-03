#! /usr/bin/env python3
# Demonstracja: typy sekwencyjne (str, list, tuple, range) i iteracja.

# ---------- list: mutowalna (można zmieniać) ----------
lista = [3, 1, 4, 1, 5]
lista.append(9)  # dodaj na koniec       -> [3, 1, 4, 1, 5, 9]
lista.insert(0, 7)  # wstaw na indeks 0     -> [7, 3, 1, 4, 1, 5, 9]
lista[1] = 30  # zmiana elementu       -> [7, 30, 1, 4, 1, 5, 9]
ostatni = lista.pop()  # usuń i zwróć ostatni  -> 9
lista.remove(1)  # usuń PIERWSZE wystąpienie 1
print(lista, ostatni)  # [7, 30, 4, 1, 5] 9
print(lista.index(4), lista.count(1), len(lista))  # 2 1 5
print(sorted(lista))  # NOWA posortowana lista; oryginał bez zmian
lista.sort(reverse=True)  # sortuje W MIEJSCU, zwraca None!
print(lista)  # [30, 7, 5, 4, 1]
print(sum(lista), max(lista), min(lista))

# Pułapka: przypisanie NIE kopiuje listy
a = [1, 2]
b = a  # b to ta sama lista
b.append(3)
print(a)  # [1, 2, 3]
c = a.copy()  # albo a[:] albo list(a): prawdziwa kopia

# ---------- tuple: niemutowalna ----------
t = (1, 2, 3)
jednoelementowa = (5,)  # przecinek jest konieczny! (5) to po prostu 5
x, y, z = t  # rozpakowanie
# t[0] = 9                  # TypeError
print(t, jednoelementowa, x + y + z)

# ---------- range: leniwy ciąg liczb ----------
print(list(range(5)))  # [0, 1, 2, 3, 4]
print(list(range(2, 10, 3)))  # [2, 5, 8]
print(list(range(5, 0, -1)))  # [5, 4, 3, 2, 1]

# ---------- wspólne operacje na sekwencjach ----------
for seq in ["abc", [1, 2, 3], (1, 2, 3), range(3)]:
    print(type(seq).__name__, len(seq), seq[0], seq[-1], seq[0] in seq, list(seq[:2]))

# ---------- iteracja ----------
owoce = ["jabłko", "gruszka", "śliwka"]
for owoc in owoce:  # po elementach (preferowane)
    print(owoc)
for i in range(len(owoce)):  # po indeksach (styl C, rzadziej)
    print(i, owoce[i])
for i, owoc in enumerate(owoce, start=1):  # indeks + element naraz
    print(i, owoc)
for owoc, cena in zip(owoce, [3, 5, 4]):  # dwie sekwencje równolegle
    print(owoc, cena)
for owoc in reversed(owoce):  # od tyłu
    print(owoc)

# while: gdy nie wiemy z góry, ile razy
n = 100
kroki = 0
while n != 1:  # problem Collatza
    n = n // 2 if n % 2 == 0 else 3 * n + 1
    kroki += 1
print("Collatz(100):", kroki, "kroków")

# break / continue / else w pętli
for k in range(2, 10):
    if k % 2 == 0:
        continue  # pomiń parzyste
    if k > 6:
        break  # przerwij pętlę
    print("nieparzysta", k)
else:
    print("to się NIE wypisze, bo był break")  # else pętli działa tylko bez break

# ---------- list comprehension ----------
kwadraty = [k**2 for k in range(6)]  # [0, 1, 4, 9, 16, 25]
parzyste = [k for k in range(10) if k % 2 == 0]  # [0, 2, 4, 6, 8]
slowa = "Ala ma kota".split()
dlugosci = [len(s) for s in slowa]  # [3, 2, 4]
print(kwadraty, parzyste, dlugosci)
print(sum(k for k in range(101)))  # 5050: generator bez nawiasów []

# Zagnieżdżone listy (macierz)
m = [[1, 2, 3], [4, 5, 6]]
print(m[1][2])  # 6
print([wiersz[0] for wiersz in m])  # [1, 4]: pierwsza kolumna
