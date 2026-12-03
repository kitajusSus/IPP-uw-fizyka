#! /usr/bin/env python3
from sys import argv,exit
def fibo_r(x):
    if x == 0:
        return 0
    if x == 1:
        return 1
    return fibo_r(x-1)+fibo_r(x-2)

def fibo_i(x):
    if x==0:
        return 0
    if x==1:
        return 1
    f0 = 0
    f1 = 1
    f2 = 0
    for i in range(1,x):
        f2 = f0+f1
        f0 = f1
        f1= f2

    return f2    

x = argv[1:]

for i in x:
    nx = int(i)
    print(f"fibo number for {nx} is equal to {fibo_r(nx)}")




