#! /usr/bin/env python3

#D.get("key", IF NOT FOUND)
#Dict(D.items()) recreates a disctionary aout of the items of D
from collections import Counter
s ="Stephen, an elbow rested on the jagged granite, leaned his palm against his brow and gazed at the fraying edge of his shiny black coat-sleeve. Pain, that was not yet the pain of love, fretted his heart. Silently, in a dream she had come to him after her death, her wasted body within"

def chars(s):
    d=dict()
    for i in s:
        if i in d:
            d[i]+=1
        else:
            d[i]=1
    return d

#this method uses a build in function 
def counc_chars(s):
    return Counter(s)
result = counc_chars(s).most_common(10) #10 most common results
#result = sorted(chars(s).items())
for char, coutn in result:
    print(f"{char}: {coutn}")
