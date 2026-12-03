#! /usr/bin/env python3
# Na podstawie: Python/zajecia23_10.py, zajecia16_10_v2.py, zajecia3/task2.py
# Temat: suma cyfr na trzy sposoby: while na liczbie, for po napisie, generator
# Użycie: python3 suma_cyfr.py 1234 999 abc


import sys

for arg in sys.argv[1:]:
    if not arg.isdigit():                   # "abc" i "-5" odpadają
        print(f"{arg}: to nie liczba naturalna")
        continue

    # Sposób 1: arytmetyka i pętla while (zajecia23_10.py)
    n, s1 = int(arg), 0
    while n:                                # while n > 0; 0 jest fałszywe
        s1 += n % 10                        # ostatnia cyfra
        n //= 10                            # obetnij ostatnią cyfrę

    # Sposób 2: for po znakach napisu (zajecia16_10_v2.py)
    s2 = 0
    for znak in arg:                        # iteracja po napisie daje kolejne znaki
        s2 += int(znak)

    # Sposób 3: wyrażenie generatorowe (zajecia3/task2.py, "poprawne podejście")
    s3 = sum(int(c) for c in arg)

    print(f"{arg}: suma cyfr = {s1} = {s2} = {s3}")
