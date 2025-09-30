class Persona:
    __edad:int
    __dni:int
    __nombre:str

    def __init__(self,edad,dni,nom):
        self.__edad = edad
        self.__dni = dni
        self.__nombre = nom
    
    def getEdad(self):
        return self.__edad
    
    def getDni(self):
        return self.__dni
    
    def getNom(self):
        return self.__nombre