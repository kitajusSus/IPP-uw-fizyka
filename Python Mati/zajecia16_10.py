# condtional statments czytaj if po prostu, ogolnie zadanie polega na tym aby zrobic liste przy naziwe programu i wyczerpac z niego wiek a pozniej sprawdzic waruni
import numpy as np
a = np.array([1,2,3,10,50,130])
#print(np.size(a))
for i in range(0,np.size(a)):
    if a[i]<= 1:
        print("baby")
    elif 1 < a[i] < 18:
        print("child")
    elif 18 <= a[i] < 120:
        print("adult")
    elif a[i]>= 120:
        print("people dont live that long")