
import sys 


x = sys.argv

print(sys.argv)



wynik = 0 
argumenty = 0 
for i in range(1,len(sys.argv)):
    arg = sys.argv[1]
    for j in range(0, len(arg)):
        if arg[j].isdigit():
            argumenty += sum(j for k in range(0,len(arg)))
            print(argumenty)
        else:
            continue
    if sys.argv[i].isdigit():
        wynik += int(sys.argv[i])
        print(wynik)
        
    else:
        continue



# poprawne podejście a nie taki pierdonik 

print("*"*60)

for arg in sys.argv[1:]:
    if arg.isdigit():
        print(sum(int(digit) for digit in arg))
    else:
        print(f'{arg} uber mega pogczhamp!!!! ')
