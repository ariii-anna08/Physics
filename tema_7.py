import numpy
from numpy import *

ceros = zeros(10)
a = arange(0, 10)
b = array([True, False])
c = a*(concatenate((b, b, b, b, b)))
x = array([5.6, 7.3, 7.7, 2.3, 4.2, 9.2])
y = arange(6.)
z = concatenate((x, y))

print(z)
print(z>5)
z.max() # Valor máximo de los elementos del array
z.min() # Valor mínimo de los elementos del array
z.mean() # Valor medio de los elementos del array
z.std() # Desviación típica de los elementos del array
z.sum() # Suma de todos los elementos del array
median(z) # Mediana de los elementos del array

#matrices
arr0 = array([[1, 2, 3], [2, 4, 6], [3, 2, 1]])
arr1 = zeros((2, 3))
arr2 = arange(1, 10).reshape(3, 3)
print(arr0, '\n', arr1,'\n', arr2)
f = concatenate((arr0[0,:], arr0[2, ::-1]+3, arr2[2, :])).reshape(3,3)
print(f)
