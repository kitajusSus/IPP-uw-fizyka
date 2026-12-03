import sys

n = int(sys.argv[1])
#n = 1234
s=0
while n:
    s+=n%10
    n//=10

print(f"Sum of numbers is equal to: {s}")