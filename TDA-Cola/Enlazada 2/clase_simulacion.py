from clase_fila import Fila
import random
class Simulacion:
    __tiempo_simulacion:int
    __reloj:int
    __frec_auto:int
    __expendedor:int # 1 expendedora
    __tiempo_llegada:int
    __fila_autos:Fila
    __cant:int
    def __init__(self):
        self.__cant = 0
        self.__tiempo_simulacion = 60
        self.__expendedor = 0 #0 si esta libre 1 si esta ocupado
        self.__reloj = 0
        self.__frec_auto = 1/5 # llegada de 1 cada 5 min
        self.__tiempo_llegada = random.expovariate(self.__frec_auto)
        self.__fila_autos = Fila()
    
    def getExpendedor(self):
        return self.__expendedor

    def getCantidad(self):
        return self.__cant
    
    def agregarUnAuto(self,UnAuto):
        self.__fila_autos.insertar(UnAuto)
        self.__cant +=  1
    
    def procesarLLegadaAutos(self):
        acum = 0
        tiempo_espera = 0
        sin_atender = 0
        prom_espera = 0
        while self.__reloj < self.__tiempo_simulacion:
            if self.__reloj >= self.__tiempo_llegada : #si llegada de un cliente
                self.agregarUnAuto(self.__reloj) #Lo inserto en la fila
                self.__tiempo_llegada = self.__reloj + random.expovariate(self.__frec_auto)

            if self.getExpendedor() == 0: #Expendedor libre

                if not self.__fila_autos.vacio(): #Evaluo que la fila no este vacia

                    llegada_cliente = self.__fila_autos.suprimir() #Elimino el cliente que ya fue atendido

                    tiempo_espera = self.__reloj - llegada_cliente #tiempo de espera en la cola

                    acum += tiempo_espera #acumulo el tiempo de espera

                    self.__expendedor = 1
            else:
                sin_atender += 1
            self.__reloj += 1 #actualizo el reloj
            tiempo_servicio = 10
            if self.getExpendedor() == 1:
                tiempo_servicio -= 1
                if tiempo_servicio == 0:
                    self.__expendedor = 0
        if self.getCantidad() > 0:  
            prom_espera = acum / self.getCantidad()
        else:
            raise ZeroDivisionError('No se puede dividir por 0')

        print(f'Clientes atendidos->{self.getCantidad()} | Clientes sin atender->{sin_atender}')
        
        return prom_espera