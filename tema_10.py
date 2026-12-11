import pylab
from pylab import *

import math
from math import *

import numpy 
from numpy import *


x = arange(10)
y = x**2
mi_dibujo, = plot(x,y)
a, = [3] #a es un numero, 3
a, b = [3, 5] #por esta razon ^^
plot(x, y, 'o')
clf()
z = x**3
p1, p2, p3 = plot(x,x,'bo-', x,y,'rd:', x,z,'g^--')

xlim(-1, 11)
ylim(-50, 850)

p1.set_marker('.')
p1.set_color('m')
clf()

x = arange(0, 5, 0.05)
p, = plot(x,log10(x)*sin(x**2))
xlabel('Eje X')
ylabel('Eje Y')
title('Mi grafica')
text(1, -0.4, 'Nota')
clf()

x = arange(0.1, 6*pi, 0.1)
y1 = sin(x)/x
y2 = sin(x)*exp(-x)
p1, p2 = plot(x, y1, x,y2)
texto1 = text(2, 0.6, r'$\frac{\sin(x)}{x}$', fontsize=20)
texto2 = text(13, 0.2, r'$\sin(x) \cdot e^{-x}$', fontsize=16)
grid()
clf()

def f1(x):
    y = sin(x)
    return y 

def f2(x):
    y = sin(x)+sin(5.0*x)
    return y

def f3(x):
    y = sin(x)*exp(-x/10.)
    return y

x = arange(0, 10*pi, 0.1)
p1, = plot(x, f1(x),'r', label='Funcion 1')
p2, = plot(x, f2(x), 'g', label='Funcion 2') 
p3, = plot(x, f3(x), 'b', label='Funcion 3')
legend(prop = {'size':10}, loc = 'upper right')


# Importo el módulo de numeros aleatorios de scipy
from numpy import random
# utilizo la función randn() del modulo random para generar
# un array de números aleatorios con distribución normal
nums = random.randn(200) # array con 200 números aleatorios
# Genero el histograma
hist(nums)
hist(nums, bins=20)
clf()

'''
x = arange(0.1, 6*pi, 0.1)
p1, = plot(x, sin(x)) #figura 1
figure(2)
p2, = plot(x, cos(x))
title('Funcion coseno')
figure(1)
title('funcion seno')
'''
 # Figura con una fila y tres columnas, activo primer subgráfico
subplot(131)
p1, = plot(x,f1(x),'r-')
subplot(132)
p2, = plot(x, f2(x), 'g')
subplot(133)
p3, = plot(x, f3(x), 'b')
clf()


col1, col2 = loadtxt('datos_2col.txt', unpack=True)
p1, = plot(col1, 'ro')
p2, = plot(col2, 'bo')
axhline(4, color='g')
axvline(20, color='r')
# Dibujo una banda horizontal de y=0 a y=2 de color azul
# y 30% de transparencia (alpha=0.3)
axhspan(0, 2, alpha=0.3, color='b')
axvspan(60, 80, alpha=0.3, color='g')
clf()



x = arange(0, 10*pi, 0.1)
p1, = plot(x, f1(x),'r', label='Funcion 1')
p2, = plot(x, f2(x), 'g', label='Funcion 2') 
p3, = plot(x, f3(x), 'b', label='Funcion 3')
legend(prop = {'size':10}, loc = 'upper right')
