#! /usr/bin/env python3
from sys import argv,exit
def is_primal(n:int):
    if n == 1:
        return False
    if n == 2:
        return True
    for i in range(2, int(n**0.5)+1):
        if n%i==0:
            return False
    return True
n = int(argv[1])
print(f"{n} is {'not' if not is_primal(n) else''}prime")