# Lista doblemente ligada
# -----------------------
# HECHA PARA EL PROYECTO. Escrita a mano, sin listas de Python ni librerias.
# Cada nodo tiene anterior y siguiente; la cabeza no tiene anterior y el
# ultimo no tiene siguiente.
from nodo_doble import NodoDoble


class ListaDoble:
    def __init__(self):
        self.cabeza = None  # primer nodo
        self.final = None   # ultimo nodo
        self.cantidad = 0

    def empty(self):  # vacia la lista por completo
        self.cabeza = None
        self.final = None
        self.cantidad = 0

    def insertar_inicio(self, item):  # agrega al principio
        nuevo = NodoDoble(item)
        if self.is_empty():
            self.final = nuevo
        else:
            nuevo.siguiente = self.cabeza
            self.cabeza.anterior = nuevo
        self.cabeza = nuevo
        self.cantidad += 1

    def insertar_final(self, item):  # agrega al final
        nuevo = NodoDoble(item)
        if self.is_empty():
            self.cabeza = nuevo
        else:
            nuevo.anterior = self.final
            self.final.siguiente = nuevo
        self.final = nuevo
        self.cantidad += 1

    def eliminar(self, item):  # quita la primera aparicion de item, regresa True si lo encontro
        actual = self.cabeza
        while actual is not None and actual.item is not item:
            actual = actual.siguiente
        if actual is None:  # no estaba
            return False
        if actual.anterior is None:  # era la cabeza
            self.cabeza = actual.siguiente
        else:
            actual.anterior.siguiente = actual.siguiente
        if actual.siguiente is None:  # era el ultimo
            self.final = actual.anterior
        else:
            actual.siguiente.anterior = actual.anterior
        self.cantidad -= 1
        return True

    def obtener(self, posicion):  # regresa el elemento en esa posicion (empieza en 0) o None
        if posicion < 0 or posicion >= self.cantidad:
            return None
        actual = self.cabeza
        i = 0
        while i < posicion:
            actual = actual.siguiente
            i += 1
        return actual.item

    def mostrar_adelante(self):  # imprime de la cabeza al final
        actual = self.cabeza
        while actual is not None:
            print(actual.item)
            actual = actual.siguiente

    def mostrar_atras(self):  # imprime del final a la cabeza
        actual = self.final
        while actual is not None:
            print(actual.item)
            actual = actual.anterior

    def is_empty(self):  # dice si la lista esta vacia
        return self.cantidad == 0

    def size(self):  # dice cuantos elementos hay
        return self.cantidad
