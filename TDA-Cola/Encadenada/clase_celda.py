class Celda:
    __items:int
    __siguiente:object

    def __init__(self,num):
        self.__items = num
        self.__siguiente = None
    
    def setSiguiente(self,nodo):
        self.__siguiente = nodo

    def getSiguiente(self):
        return self.__siguiente
    
    def getItems(self):
        return self.__items