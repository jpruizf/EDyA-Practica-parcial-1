class Nodo:
    __items:int
    __siguiente:object

    def __init__(self,xnum):
        self.__items = xnum
        self.__siguiente = None

    def setSiguiente(self,nodo):
        self.__siguiente = nodo

    def getSiguiente(self):
        return self.__siguiente
    
    def getItems(self):
        return self.__items