# lets call it factor.py JUST LIKE LINUX IS MAKING IT WAAAHAAHELI:w
from sys import argv
argument = argv[1]

def factior(liczba:int): 
    liczba = int(liczba)

    if liczba==1:
        return True
    elif liczba == 2:
        return True
    for i in range(2, int(liczba**0.2 + 1)):
        if liczba%i ==0:
            return False
        else:
            return True
#print(argv[1]+1 )


print(factior(argument))
