import numpy as np

def function(x):
    #Это наша функция чёрного ящика.
    #Наша задача - её аппроксимировать, при том если мы используем нейросеть, то мы не даём ей доступ к blackbox.py
    return np.abs(np.sqrt(np.abs(np.sin(x)*np.cos(x)))+np.sin(x)+1)
