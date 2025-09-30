from clase_pila import Pila
from clase_persona import Persona
def test():
    try:
        p = Pila()
        edad = (17)
        dni = (44556171)
        nom = ('Micaela')
        Unapersona = Persona(edad,dni,nom)
        p.insertar(Unapersona)
        edad = (27)
        dni = (40756171)
        nom = ('Maria')
        Unapersona = Persona(edad,dni,nom)
        p.insertar(Unapersona)
        p.recorrerPila()
        x = p.suprimir()
        print(f'elemento eliminado->{x}')
        p.recorrerPila()
    except: ValueError('Error al insertar el elemento en la pila')



if __name__ == '__main__':
    test()