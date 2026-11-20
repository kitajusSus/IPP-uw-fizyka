# zadanie fibonacci
# jakie jest zadania generalnie bo ja nie wiem bo robiłem neovim


from sys import argv, exit
from typing import Dict

x = int(argv[1])


def fibo(x):
    if x <= 0:
        return 0
    if x == 1:
        return 1
    return fibo(x - 1) + fibo(x - 2)


print(fibo(x))


def fibo_1(ktory):

    if ktory == 0 or ktory == 1:
        return 0
    f = 0
    f1 = 1
    f2 = 2
    for i in range(ktory - 2):
        f += f2 + f1
        f1 = f2
        f2 = f
        print(f"{i - 2} liczba to: {f}")

    return 0


fibo_1(x)


""" 
its hated  that data struckers in python are more like


```python
# tuple


(1,2,3,4,5) #immutable 
```
"""
