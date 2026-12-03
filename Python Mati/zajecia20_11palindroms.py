#! /usr/bin/env python3
#szukamy palindromow o dlugosci minimum 7
from sys import argv,exit
with open(argv[1]) as f:
    list =[]
    minl=7
    for line in f:  
        l = line.strip('\n').lower()
        if l==l[::-1] and len(l)>=minl: # it should be oposite way of implementing coditions, easiest up front
            list.append(l)
    for line in list:
        print(line)

