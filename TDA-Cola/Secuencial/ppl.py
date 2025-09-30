from clase_fila import Fila_Circular


def test():
    f = Fila_Circular(4)
    f.insertar(3)
    f.insertar(2)
    f.insertar(1)
    f.mostrar()
    xnum = f.suprimir()
    print(f'Elemento eliminado->{xnum}')




if __name__ =='__main__':
    test()
