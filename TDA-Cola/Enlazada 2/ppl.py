from clase_simulacion import Simulacion
def test():
    s = Simulacion()
    prom = s.procesarLLegadaAutos()
    print(f'Tiempo promedio de espera->{prom}')


if __name__ == '__main__':
    test()