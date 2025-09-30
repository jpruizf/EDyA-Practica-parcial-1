class Nodo:
    __item:int
    __sig:object
    def __init__(self,elem):
        self.__item = elem
        self.__sig = None
    
    def setSig(self,nodo):
        self.__sig = nodo
    
    def getSig(self):
        return self.__sig
    
    def getItem(self):
        return self.__item