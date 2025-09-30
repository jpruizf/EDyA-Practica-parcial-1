from clase_nodo import Nodo
class Fila:
    __pr:Nodo
    __ul:Nodo
    __cant:int

    def __init__(self)->None:
        self.__pr = None
        self.__ul = None
        self.__cant = 0

    def vacio(self):
        return self.__cant == 0
    
    def insertar(self,elem):
        nuevo = Nodo(elem)
        nuevo.setSig(self.__pr)
        if self.__ul is None:
            self.__pr = nuevo
        else:
            self.__ul = nuevo
        self.__cant += 1
    
    def suprimir(self):
        if not self.vacio():
            dato = self.__pr.getItem()
            aux = self.__pr
            self.__pr = self.__pr.getSig()
            del aux
            self.__cant -= 1
        else:
            print('fila vacia')
        return dato
    
    def recuperarPr(self):
        return self.__pr
    
    def recorrerFila(self):
        i = 0
        aux = self.__pr
        while aux != None and i < self.__cant:
            print(f'Elementos de la fila->{aux.getItem()}')
            i += 1
            aux = aux.getSig()