with open("numbers.txt") as f:
    text =f.read()
chunks = text.split()
d=dict()
for i in range(0,101):
    d[i]=1
for p in chunks:
    pint = int(p)
    if d[pint]==1:
        d[pint]=0
    elif d[pint]==0:
        d[pint]=1
for char in d:
    if d[char]==1:
        print(char)