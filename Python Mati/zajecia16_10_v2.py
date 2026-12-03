import sys

#str = ["-12", "15", "120","1425"]
str = sys.argv[1:] #read every single element from the comand list 
# if we would want to get the argument from the command line we would have to declare that str = sys.argv[1] which is interpretted as a string
# so we have to change type of variable to int
for j in str:
    s = 0
    if not j.isdigit():
        print("not a digit")
    else:
        for i in j: # iterates over every letter of the string, for example: "123", when iterated i  would be equal to 1,2,3 etc.
            j=int(i)
            s+=j
        print(s)

#q = sum(int(i) for i in str)
#print(q)
 # it is possible to check something directly co?
 #Next lecture will be about while. 

