"""
Zadanie 1
make a list of unique words one on each like extracter from a text tile definie a word to be a string of non
blank characters separated from itd neighbors by blanks striped of any punctuatnion and consisting of letters
only
b
"""

import string

# s = string.punctuation
file = "../zajecia6/odyseusz.txt"
with open("../zajecia6/odyseusz.txt", encoding="utf-8") as file:
    slowa = set(file.read().lower().split())


# text = open(file)
#
# text = split(text)
print(slowa)
