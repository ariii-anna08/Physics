import numpy
from numpy import *

import pylab
from pylab import *

import math
from math import *

t, flujo, error_flujo = loadtxt('fotometria.txt', unpack=True)

#apartado a
def p_estadisticos(a):
    return a.mean(), median(a), a.std()
#b
media, mediana, desviacion = p_estadisticos(flujo)
print(f'media {media:.2f}, mediana {mediana:.2f}, desviacion estandar {desviacion:.2f}')

#c
media_ponderada = average(flujo, weights=1/(error_flujo**2))
print(f'{media_ponderada:.2f}')

#d
varianza_diferente = media_ponderada**(1/2)
diferencia = flujo>(media+(2*varianza_diferente))
z = ones(40)
total = z*diferencia

print(f'son {int(total.sum())} y estan asi {flujo*diferencia}')

#e
media1 = varianza_diferente
media2 = -media1
subplot(121)
errorbar(t, flujo, yerr=error_flujo, fmt='bo', label='hola')
axhline(media_ponderada)
axhspan(media2, media1, alpha=0.3, color='r')
apartado_d, = plot(t, (diferencia*flujo), 'g^')
#f
xlabel('Tiempo(horas)')
ylabel('Flujo(mJy)')
title('Flujo frente al tiempo')
legend(prop = {'size':10}, loc = 'upper right')

#e
subplot(122)
hist(flujo, bins=12)
axvline(mediana)
#f
xlabel('Flujo(mJy)')
title('Histograma del flujo')
legend(prop = {'size':10}, loc = 'upper right')

#g
savefig('fotometria.pdf')
