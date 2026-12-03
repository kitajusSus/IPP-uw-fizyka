import random as rand
#summing program
s = rand.randrange(0,100)
l = 0
while True:
    n = input("number5")
    if n.isdigit():
       l+=1
       if int(n) == s:
           print(f"You guessed number in {l} tries")
           break
       elif int(n)>s:
           print("The number you're looking for is smaller")
       elif int(n)<s:
           print("The number you're looking for is bigger")
    elif not n.isdigit() and n[0] !="-":
        print(f"{n} not a number")
    else:
        print("It is positive number")

        
     
