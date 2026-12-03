#! /usr/bin/env python3
#szuakmy słow ktore sa odwrtonoscia slow 
from sys import argv,exit
with open(argv[1]) as f:
    d=dict()
    for line in f:  
        l = line.strip('\n').lower()
        inv = l[::-1]
        for lin in f:
            list.append(l)
    for line in list:
        print(line)
