#! /usr/bin/env python3
from sys import argv,exit

x = argv[1:]   
def factorial_r(nx):
        if nx == 0 or nx == 1:
          return 1
        return nx*factorial_r(nx-1) 
def factorial_i(nx):
        if nx == 0 or nx == 1:
            return 1
        s=1
        for i in range(1,nx+1):
            s*=i
        return s
for j in x:
    try:
        nx = int(j)
        if nx<1:
            raise ValueError
    except (ValueError, IndexError):
        exit(f"{nx} Is not a integer")
    print(f"factorial of {nx} is equal to: {factorial_i(nx)}")
 
   
   