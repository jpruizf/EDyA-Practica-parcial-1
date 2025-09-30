from clase_nodo import Nodo
class Fila:
    __pr:Nodo
    __ul:Nodo
    __cant:int

    def __init__(self):
        self.__pr = None
        self.__ul = None
        self.__cant = 0

    def insertar(self,elem):
        nuevo=Nodo(elem)
        nuevo.setSig(self.__pr)
        if self.__ul is None:
            self.__pr = nuevo
        else:
            self.__ul.setSig(nuevo)
        self.__ul = nuevo
        self.__cant += 1
    
    def vacia(self):
        return self.__cant == 0
    
    def recorrerFila(self):
        aux = self.__pr
        i = 0
        while aux!=None and i < self.__cant:
            print(f'Elementos en la fila->{aux.getItem()}')
            i += 1
            aux = aux.getSig()