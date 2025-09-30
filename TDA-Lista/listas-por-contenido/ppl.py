from clase_lista import Lista

def test():
    l = Lista()

    l.insertar(0)
    l.insertar(3)
    l.insertar(2)
    l.insertar(1)
    l.recorrer()
    dato = l.suprimir(3)
    print(f'elemento eliminado{dato}')
    l.recorrer()





if __name__ == '__main__':
    test()