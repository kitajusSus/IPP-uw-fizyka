# zadanie dotyczny sprawdzania czy liczba jest liczba pierwsza czy nie



from sys import argv 


try: 
    number = int(argv[1])
    if number<1:
        raise ValueError
except (IndexError, ValueError):
    exit(f"{argv[0]}: ŻŁYYYYYYYYYYYYYYYYYYY ARGUMENT")

if number == 1:
    print(f"{number}: is not prime.")
    exit()

for i in range(2,number):
    reszta = number % i

    if reszta== 0: 
        sprawdzam = number / i 
        print(f"Dla {i} liczba {number} jest podzielna i wynosi {sprawdzam}")
        print("Czyli nie pierwsza")
        break;
    #   print(f"dla której nie ma reszty zero  {i}")



def is_prime(argument):
    return True



print(f"{number} is {'not' if not is_prime(number) else ''} prime")

