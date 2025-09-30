from clase_nodo import Nodo

class Pila:
    __cabeza:Nodo
    __tope:int
    __cant:int

    def __init__(self):
        self.__cabeza = None
        self.__tope = -1
        self.__cant = 0
    
    def vacia(self):
        return self.__tope == -1
    
    def insertar(self,xnum):
        nuevo = Nodo(xnum)
        nuevo.setSiguiente(self.__cabeza)
        self.__cabeza = nuevo
        self.__cant += 1
        self.__tope += 1
    
    def suprimir(self):
        if self.vacia():
            print('Pila vacia')
        else:
            dato = self.__cabeza.getItems()
            aux = self.__cabeza
            self.__cabeza = self.__cabeza.getSiguiente()
            del aux
            self.__tope -= 1
            self.__cant -= 1
        return dato
    
    def getPrimero(self):
        return self.__cabeza.getItems()
    
    def getRecuperarNodo(self):
        return self.__cabeza
    
    def recorrer(self):
        aux = self.__cabeza
        i = 0
        while aux != None and i < self.__tope:
            print(f'Elemento de la pila->{aux.getItems()}')
            aux = aux.getSiguiente()
            i += 1