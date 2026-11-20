text = " jeden dwa trzy  "
file = open("../zajecia6/odyseusz.txt")
import os
from collections import Counter

# z ciekawosci sprawdzaem
bytes = os.path.getsize("../zajecia6/odyseusz.txt")
print(bytes / 1024**2)


def count_chars(text):
    return Counter(text)


# wynik = count_chars(file).most_common
# print(wynik)
result = count_chars(file).most_common()
print(result)

for char, count in result:
    print(f"{repr(char)}, for {char} : {count}")
