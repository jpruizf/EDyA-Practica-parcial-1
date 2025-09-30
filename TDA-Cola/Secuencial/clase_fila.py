import numpy as np

class Fila_Circular:
    __items:np.ndarray
    __dimension:int
    __pr:int
    __ul:int
    __cant:int

    def __init__(self,dim):
        self.__dimension = dim
        self.__items = np.empty(self.__dimension,dtype=int)
        self.__cant = 0
        self.__pr = 0
        self.__ul = 0
        self.__cant = 0
    
    def vacia(self):
        return self.__cant == 0
    
    def insertar(self,num):
        if self.__cant == self.__dimension:
            print('Fila LLena')
        else:
            self.__items[self.__ul] = num
            self.__ul = (self.__ul+1)%self.__dimension
            self.__cant += 1
    
    def suprimir(self):
        if self.vacia():
            print('Fila vacia')
        else:
            x = self.__items[self.__pr]
            self.__pr = (self.__pr+1)%self.__dimension
            self.__cant += 1
        return x
    
    def mostrar(self):
        if not self.vacia():
            i = self.__pr
            for i in range(self.__cant):
                print(f'Elementos de la fila->{self.__items[i]}')
                i=(self.__pr+1)%self.__dimension
                