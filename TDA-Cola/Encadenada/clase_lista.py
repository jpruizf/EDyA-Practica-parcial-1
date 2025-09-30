from clase_celda import Celda

class Fila_Items:
    __cabeza:Celda
    __tope:Celda
    __cant:int

    def __init__(self):
        self.__cabeza = None
        self.__tope = None
        self.__cant = 0
    
    def vacia(self):
        return self.__cant == 0
    
    def insertarItems(self,xnum):
        nodo = Celda(xnum)
        nodo.setSiguiente(self.__cabeza)
        if self.__tope is None:
            self.__cabeza = nodo
        else:
            self.__tope.setSiguiente(nodo)
        self.__tope = nodo
        self.__cant += 1

    def suprimir(self):
        if not self.vacia():
            aux = self.__cabeza
            dato = self.__cabeza.getItems()
            self.__cabeza = self.__cabeza.getSiguiente()
            self.__cant -= 1
            del aux
        else:
            print('Fila vacia')
        return dato
    
    def recuperarpr(self):
        return self.__cabeza
    
    def recorrer(self):
        aux = self.__tope
        i = 0
        while aux != None and i < self.__cant:
            print(f'Elemento en fila->{aux.getItems()}')
            aux = aux.getSiguiente()
            i += 1