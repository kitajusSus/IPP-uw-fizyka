#! /usr/bin/env python3
'''
we have to to determine: is a random number primal or not
'''
from sys import argv,exit

try:
    number = int(argv[1])
    #dla niezgadzacych sie wartosci sami mozemy poprosic aby wyrzucilo blad
    if number<1:
        raise ValueError
except (IndexError, ValueError):
    exit(f"{argv[0]}:incorrect argument")
if number == 1:
    print("one is not a primal number")
    exit()

l=2 
i=0
while i==0 and l!=int(number**0.5) + 1:
    if number%l==0:
        i+=1
    else:
        l+=1
if i==0:
    print("pierwsza")
elif i==1:
    print("niepierwsza")

