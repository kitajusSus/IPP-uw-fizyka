file = open("../zajecia6/odyseusz.txt", "r")


lines = []
words = []
chars = []

# lista = dict{}
i = 1
j = 0
with file as f:
    for line in f:
        linelen = 0

        words.append(line.split())
        lines.append(i)
        for j in range(len(words[i - 1])):
            linelen += len(words[i - 1][j])
        chars.append(linelen)
        i += 1


print(
    f"Najwieksza ilość znaków w linii to {max(chars)} jest to w linni {chars.index(max(chars))} !!!!"
)

indeks = chars.index(max(chars))
longest = words[indeks]

print(longest)
