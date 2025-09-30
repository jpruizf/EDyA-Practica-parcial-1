import numpy as np

class Pila:
    __items:np.ndarray
    __dimension:int
    __tope:int
    __cant:int

    def __init__(self,dim):
        self.__dimension = dim
        self.__items = np.empty(self.__dimension,dtype=int)
        self.__tope = -1

    def vacia(self):
        return self.__tope == -1
    
    def insertar(self,num):
        if self.__tope < self.__dimension-1:
            self.__tope += 1
            self.__items[self.__tope] = num
        else:
            print('Pila LLena')
    
    def suprimir(self):
        if self.vacia():
            print('Pila vacia')
        else:
            x = self.__items[self.__tope]
            self.__tope += 1
        return x
    def mostrar(self):
        if not self.vacia():
            for i in range(self.__tope, -1, -1):
                print(f'Elementos de la pila->{self.__items[i]}')
        else:
            print('Pila vacia')