from sys import argv, exit 

x = argv[1:]
try:
    nx = int(x)
    if nx <1:
        raise ValueError
    except (ValueError, IndexError):
        exit(f"{x} is not an int") 

def factorial_r(nx):
    if nx == 1 or nx == 0:
        return 1
    return nx*factorial_r(nx-1)


def factorial_i(nx):
    if nx  == 0 or nx == 1: 
        return 1
    s = 1 
    for i in range(1, n-1):
        return 1

    return 0
