from blackbox import *
import numpy as np

def descendant(f,x,h):
    #Возвращаем значение на которое нужно уменьшить x, чтобы приблизиться к минимуму функции.
    return (f(x+h)-f(x-h))
x=6
h=1e-3
steps=1000

for step in range(steps):
    x-=descendant(function,x,h)

print(f'Final loss: {abs(function(x))}')
