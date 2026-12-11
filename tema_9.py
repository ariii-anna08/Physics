import math
from math import *

import numpy 
from numpy import *
from numpy import random

fs = open('mi_fichero.txt', 'w')
fs.write('El fichero tiene q tener escrito al menos esto \n')
fs.close()

fd = open('datos.txt', 'w')
for i in range(10):
    fd.write(f'{i} {(e**i):.4f}\n')
fd.close()

fd_leer = open('datos.txt', 'r')
x_datos = []
y_datos = []
lineas = fd_leer.readlines()
for linea in lineas:
    x, y = linea.split()
    x_datos.append(x)
    y_datos.append(y)
fd_leer.close()
#print(f'x {x_datos}, y {y_datos}')
    

x_datos , y_datos = array(x_datos), array(y_datos)
# Leemos el fichero que acabamos de crear y
# extraemos las dos columnas y las almacenamos en los arrays x e y
x, y = loadtxt("datos.txt", unpack = True)
# Guardamos el fichero "datos2.txt" (creándolo) que contiene los arrays x e y
# en un formato de 2 filas y 10 columnas
savetxt("datos2.txt", (x, y))

d = loadtxt("datos2.txt")
savetxt("datos3.txt", c_[x, y], fmt='%2d %9.4f')
#funcion = loadtxt()
'''# tiempo x1 x2
1.0 1.2 1.4
2.0 2.1 2.3
3.0 3.3 3.0
4.0 4.2 4.2
5.0 5.1 5.1
podemos leerlo de esta manera:
d = loadtxt("datos.txt") # d es un array de 6 x 3
t = d[:,0] # columna 1 (tiempo)
x1 = d[:,1] # columna 2 (x1)
x2 = d[:,2] # columna 1 (x2)
pero si queremos pasarlo directamente a arrays individuales debemos usar el parámetro unpack=True, que lo que hace
es intercambiar filas por columnas (traspuesta del array):
t, x1, x2 = loadtxt("datos.txt", unpack=True)
Lo anterior sólo es necesario si el fichero tiene varias columnas, si sólo tiene una no hace falta usar unpack=True.
Supongamos ahora que estamos interesados en leer los datos de un fichero a partir de la línea 50 y no desde el principio y que además las columnas están separadas por comas en lugar de espacios; podemos indicarlo con parámetros
adicionales:
x, y = loadtxt("datos.txt", skiprows=49, delimiter=",")
'''


'''ej 1 En el fichero datos_2col.txt hay dos columnas de datos. 
Calcular la raíz cuadrada de los valores de la primera columna 
y el cubo de la segunda y escribirlos a un nuevo fichero de dos
columnas, pero solo para las entradas cuyos valores de la
segunda columna de datos original sean mayor o igual a 0.5.
'''
fr = open('fotometria.txt','w')
fr.write('#hola\n')
for i, j, k in zip(random.randn(40), random.randn(40), random.randn(40)):
    if(i<0):
        i=-i
    if(j<0):
        j=-j
    if(k<0):
        k=-k
    fr.write(f'{i} {j} {k}\n')
fr.close()

d = loadtxt('datos_2col.txt')
x = d[:,0]
y = d[:,1]
x_nueva = (array(x)*(array(x)>0.5))**(1/2)
y_nueva = (array(y)*(array(y)>0.5))**3
savetxt('solucion_ej1.txt', c_[x_nueva, y_nueva], fmt='%.3f')
