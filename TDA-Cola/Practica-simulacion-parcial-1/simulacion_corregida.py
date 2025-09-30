from clase_fila import Fila
import random

class Simulación:
	__fila:Fila
	__tiempo_simulacion:int
	__tiempo_atencion:int
	__frec_llegada:int
	__empleado_ocupado:bool
	__tiempo_restante_atencion:int

	def __init__(self,tiempo_sim = 300, tiempo_atencion = 15, frec = 10):
		self.__fila = Fila()
		self.__tiempo_simulacion = tiempo_sim
		self.__tiempo_atencion = tiempo_atencion
		self.__frec_llegada = frec
		self.__empleado_ocupado = False
		self.__tiempo_restante_atencion = 0

	def llega_cliente(self):
		return random.random()<= 1/ self.__frec_llegada

	def iniciar_atencion(self, reloj):
		cliente = self.__fila.suprimir()
		espera = reloj - cliente
		self.__tiempo_restante_atencion = self.__tiempo_atencion
		self.__empleado_ocupado = True
		return espera

	def activar_simulacion(self):
		reloj = 0
		clientes_atendidos = 0
		acum_espera = 0
		
		while reloj < self.__tiempo_simulacion:
			#llegada del cliente
			if self.llega_cliente():
				self.__fila.insertar(reloj)
			#atencion del cliente

			if self.__empleado_ocupado:
				self.__tiempo_restante_atencion -= 1
				if self.__tiempo_restante_atencion == 0:
					self.__empleado_ocupado = False
			elif not self.__fila.vacio():
				espera = self.iniciar_atencion(reloj)
				acum_espera += espera
				clientes_atendidos += 1
			reloj += 1

		#resultados
		print(f'Clientes atendidos->{clientes_atendidos}')
		print(f'Tiempo total de espera acumulado->{acum_espera} minutos')
		if clientes_atendidos > 0:
			promedio = acum_espera / clientes_atendidos
			print(f'Tiempo promedio de espera por cliente->{promedio}minutos')
		else:
			print('No se atendieron clientes')





