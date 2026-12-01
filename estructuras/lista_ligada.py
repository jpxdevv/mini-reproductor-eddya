# Lista ligada sencilla
# ---------------------
# HECHA PARA EL PROYECTO (no estaba entre los archivos del curso).
# Se escribio a mano, sin listas de Python ni librerias, reutilizando el Nodo
# del curso (nodo.py: item, siguiente).
#
# Uso en el proyecto: biblioteca de canciones (datos.py) y la lista de
# canciones que guarda cada nodo de los arboles de busqueda (busqueda.py).
from nodo import Nodo


class ListaLigada:
    def __init__(self):
        self.cabeza = None  # primer nodo de la lista
        self.final = None   # ultimo nodo, lo guardamos para insertar al final en O(1)
        self.cantidad = 0

    def empty(self):  # vacia la lista por completo
        self.cabeza = None
        self.final = None
        self.cantidad = 0

    def insertar_inicio(self, item):  # agrega un elemento al principio
        nuevo = Nodo(item)
        nuevo.siguiente = self.cabeza
        self.cabeza = nuevo
        if self.final is None:  # si estaba vacia el nuevo tambien es el ultimo
            self.final = nuevo
        self.cantidad += 1

    def insertar_final(self, item):  # agrega un elemento al final
        nuevo = Nodo(item)
        if self.is_empty():  # si esta vacia el nuevo es el primero y el ultimo
            self.cabeza = nuevo
        else:
            self.final.siguiente = nuevo  # el ultimo actual apunta al nuevo
        self.final = nuevo
        self.cantidad += 1

    def eliminar(self, item):  # quita la primera aparicion de item, regresa True si lo encontro
        anterior = None
        actual = self.cabeza
        while actual is not None and actual.item is not item:
            anterior = actual
            actual = actual.siguiente
        if actual is None:  # no estaba
            return False
        if anterior is None:  # era el primero
            self.cabeza = actual.siguiente
        else:
            anterior.siguiente = actual.siguiente
        if actual is self.final:  # si era el ultimo, el anterior pasa a ser el ultimo
            self.final = anterior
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

    def primero(self):  # regresa el primer nodo para recorrer con nodo.siguiente
        return self.cabeza

    def mostrar(self):  # imprime todos los elementos, uno por renglon
        if self.is_empty():
            print("La lista esta vacia")
            return
        actual = self.cabeza
        while actual is not None:
            print(actual.item)
            actual = actual.siguiente

    def is_empty(self):  # dice si la lista esta vacia
        return self.cantidad == 0

    def size(self):  # dice cuantos elementos hay
        return self.cantidad
