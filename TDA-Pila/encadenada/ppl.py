from clase_pila import Pila

def test():
    pl = Pila()
    pl.insertar(1)
    pl.insertar(2)
    pl.insertar(3)
    pl.recorrer()
    x = pl.suprimir()
    print(f'Numero eliminado->{x}')
    num = pl.getPrimero()
    print(f'Primer elemento->{num}')
    pl.recorrer()
    




if __name__ == '__main__':
    test()