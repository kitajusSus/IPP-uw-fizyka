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
l = argv[1:]
for i in l:
    try:
        n = int(i)
    except (IndexError, ValueError):
        continue
    while n!=1:
        for j in range(2,int(n**0.5)+2):
            if is_primal(j) and n%j==0:
                print(f"{j}")
                break
        n=n//j
    print("\n")