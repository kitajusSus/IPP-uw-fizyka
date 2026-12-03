#! /usr/bin/env python3 
# zadaniem jest zliczenie liczby slow unikalnych w pliku tekstowym
import string
pun = string.punctuation
f = open("/dmj/2026/mw494132/Python/Ulysses.txt")
text = read(f)

s = text.split()
d =dict()
for i in s:
    s1 =set(i)
    if d[i]==0:
        d[i]+=1
    
for char, coutn in d:
    print(f"{char}: {coutn}")