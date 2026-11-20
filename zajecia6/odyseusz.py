tekst = open("odyseusz.txt", "r")


def count_chars(text):
    counters = {}
    for char in text:
        if char in counters:
            counters[char] += 1
        else:
            counters = 1
    return counters


count_chars(tekst)


# i potem policzyć ile razy dana liczba występuje w tekście
