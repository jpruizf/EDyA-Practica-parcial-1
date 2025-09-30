from clase_lista import Fila_Items

def test():
    f = Fila_Items()
    f.insertarItems(5)
    f.insertarItems(2)
    f.insertarItems(3)
    f.insertarItems(8)
    x = f.suprimir()
    print(f'Numero suprimido->{x}')
    nodo = f.recuperarpr()
    print(nodo.getItems())
    f.recorrer()

if __name__ == '__main__':
    test()