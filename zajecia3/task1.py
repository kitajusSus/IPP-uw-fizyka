import sys



print(sys.argv)
argument = sys.argv


if argument[1] == 'skibidi':
    print("powinno być git")

# join. robi przytulanie :)

print(*sys.argv)

for i in range(0,2):
    print(argument[i])




print(''.join(sys.argv))
print(", ".join(sys.argv))

wiek = input("Enter your age: ")

age = int(wiek)
"""
if age <= 1:
    print("you cannot exist")
elif age <=18:
    print("you are a child")
elif age <=25: 
    print("You are an kinda and adult YOU CAN VOTE")
elif age > 25:
    print("you are REAL ADULT")
else:
    print("YOU OOOOOOOOOOLD")
"""

def wiek(x):
    age = int(x)
        
    if age < 1:
        print("you cannot exist")
    elif age <=18:
        print("you are a child")
    elif age <=25: 
        print("You are an kinda and adult YOU CAN VOTE")
    elif age > 25:
        print("you are REAL ADULT")
    else:
        print("YOU OOOOOOOOOOLD")


inPut = sys.argv
"""
print(inPut,enumerate(inPut))
print(int(inPut[1]))
"""

for i in range(0, len(inPut)):
    try:
        wiek(inPut[i])
    except ValueError:
     continue

    






