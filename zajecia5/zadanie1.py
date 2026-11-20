# silly numebr guesser 

import matplotlib.pyplot as japko 
import random as pomidor



#inicialisation of randomised generator
a = pomidor.seed(5)

array = []
for i in range(1,50):
    liczba_kolejna = pomidor.randint(i,50)
    array.append(liczba_kolejna)

fig = japko.plot()
histogram = japko.hist(array, fig)

print(histogram)
