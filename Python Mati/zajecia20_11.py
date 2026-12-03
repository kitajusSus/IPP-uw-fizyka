#! /usr/bin/env python3

txt = open("Ulysses.txt")
txt.seek(0)
longest = 0
list=[]
for line in txt:
    lin =line.strip('\n') 
    l = len(lin)
    if longest < l:
        longest=l
        list.clear()
        list.append(lin)
    elif longest == l:
        list.append(lin)
        
print(longest,"\n")
for line in list:
    print(line)