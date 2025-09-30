from clase_cola import Fila
import random
class Simulacion:
    __cola:Fila
    __tiempo_simulacion:int
    __cajero_1:int
    __cajero_2:int
    __frec_llegada:int

    def __init__(self):
        self.__tiempo_simulacion = 300 #5hs de simulacion
        self.__cajero_1 = 6
        self.__cajero_2 = 4
        self.__frec_llegada = 3
        self.__cola = Fila()
    
    def pago_pensiones(self):
        reloj = 0
        cont_cajero1 = 0
        cont_cajero2 = 0
        while reloj < self.__tiempo_simulacion:
            personas = random.randint(1,20)
            if random.random() <= 1/self.__frec_llegada:
                if self.__cola.vacia():
                    self.__cola.insertar(personas)
                else:
                    if reloj <= self.__cajero_2:
                        cont_cajero2 += 1
                    elif reloj <= self.__cajero_1:
                        cont_cajero1 += 1

            reloj += 1
        
        print(f'Total de personas atendidas cajero 2->{cont_cajero2}|cajero 1->{cont_cajero1}')