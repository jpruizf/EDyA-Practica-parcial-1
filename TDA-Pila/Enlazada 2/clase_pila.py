from clase_nodo import Nodo
class Pila:
    __tope:Nodo
    __cant:int

    def __init__(self):
        self.__tope = None
        self.__cant = 0
    
    def vacia(self):
        return self.__cant == 0
    
    def insertar(self,UnaPersona):
        nuevo = Nodo(UnaPersona)
        nuevo.setSig(self.__tope)
        self.__tope = nuevo
        self.__cant += 1
    
    def suprimir(self):
        if not self.vacia():
            dato = self.__tope.getItem().getDni()
            aux = self.__tope
            self.__tope = self.__tope.getSig()
            del aux
            self.__cant -= 1
        else:
            print('Pila vacia')
        return dato
    
    def recuperarUl(self):
        return self.__tope
    
    def recorrerPila(self):
        i = 0
        aux = self.__tope
        while aux != None and i < self.__cant:
            print(f'Elementos en la Pila->{aux.getItem().getEdad(),aux.getItem().getDni(),aux.getItem().getNom()}')
            aux = aux.getSig()