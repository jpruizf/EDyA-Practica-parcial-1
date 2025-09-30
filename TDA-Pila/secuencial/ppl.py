from clase_pila import Pila

def test():
    p = Pila(4)
    p.insertar(0)
    p.insertar(1)
    p.insertar(2)
    xnum = p.suprimir()
    print(f'Numero eliminado->{xnum}')
    p.mostrar()





if __name__ =='__main__':
    test()