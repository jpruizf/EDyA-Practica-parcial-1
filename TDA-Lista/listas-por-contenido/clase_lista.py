from clase_nodo import Nodo

class Lista:
    __cabeza:Nodo
    __ult:Nodo
    __cant:int

    def __init__(self):
        self.__cabeza = None
        self.__ult = None
        self.__cant = 0

    def vacia(self):
        return self.__cant == 0
    
    def getPos(self,dato):
        i = 0
        aux = self.__cabeza
        while aux != None:
            if dato == aux.getItem():
                pos = i
            else:
                i += 1
                aux = aux.getSig()
        return pos
    
    def insertar(self, elem):
        nodo = Nodo(elem)
        if self.vacia():
            nodo.setSig(self.__cabeza)
            self.__cabeza = nodo
            self.__ult = nodo
            self.__cant += 1
        else:
            aux = self.__cabeza
            ant = None
            while aux != None and aux.getItem() < elem:
                ant = aux
                aux = aux.getSig()
                if ant is None:
                    nodo.setSig(self.__cabeza)
                else:
                    nodo.setSig(aux)
                    ant.setSig(nodo)
                    if aux is None:
                        self.__ult = nodo
            self.__cant += 1
    def recorrer(self):
        aux = self.__cabeza
        i = 0
        while aux != None and i < self.__cant:
            print(f'Elementos->{aux.getItem()}')
            aux = aux.getSig()
    def buscar(self,elem):
        aux = self.__cabeza
        bandera = False
        i = 0
        while not bandera and aux != None:
            if elem == aux.getItem():
                bandera = True
                nodo = aux
                print('Dato encontrado')
            else:
                i += 1
        return nodo
    def suprimir(self,elem):
        if self.vacia():
            print('Lista vacia')
        else:
            nodo = self.buscar(elem)
            dato = nodo.getItem()
            del nodo
            self.__cant -= 1
        return dato
    
    '''def busqueda_binaria(self,dato):
        cota_inf=0
        cota_sup=(self.__cant - 1)
        medio=(cota_inf+cota_sup)/2
        aux = self.__cabeza
        while cota_inf < cota_sup and dato < aux.getItem():
            pos = self.getPos(dato)
            if pos < medio:
                cota_sup = medio - 1
            else:
                cota_inf = medio + 1
            medio = (cota_inf+cota_sup)/2
        if cota_inf <= cota_sup:
            valor = -1
        else:
            return medio'''