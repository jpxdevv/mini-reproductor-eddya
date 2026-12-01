# Lista doblemente ligada circular
# --------------------------------
# HECHA PARA EL PROYECTO (no estaba entre los archivos del curso).
# Se escribio a mano, sin listas de Python ni librerias.
#
# Cada nodo tiene anterior y siguiente. Es circular: el siguiente del ultimo es
# la cabeza y el anterior de la cabeza es el ultimo.
#
# Uso en el proyecto: lista de reproduccion (playlist.py).
from nodo_doble import NodoDoble


class ListaDobleCircular:
    def __init__(self):
        self.cabeza = None  # primer nodo; el ultimo es self.cabeza.anterior
        self.cantidad = 0

    def empty(self):  # vacia la lista por completo
        self.cabeza = None
        self.cantidad = 0

    def ultimo(self):  # regresa el ultimo nodo o None
        if self.is_empty():
            return None
        return self.cabeza.anterior

    def insertar_final(self, item):  # agrega al final en O(1); regresa el nodo creado
        nuevo = NodoDoble(item)
        if self.is_empty():  # un solo nodo se apunta a si mismo
            nuevo.anterior = nuevo
            nuevo.siguiente = nuevo
            self.cabeza = nuevo
        else:
            ultimo = self.cabeza.anterior
            nuevo.anterior = ultimo
            nuevo.siguiente = self.cabeza
            ultimo.siguiente = nuevo
            self.cabeza.anterior = nuevo
        self.cantidad += 1
        return nuevo

    def insertar_en(self, posicion, item):  # inserta para que item quede en esa posicion; regresa el nodo
        if self.is_empty() or posicion >= self.cantidad:
            return self.insertar_final(item)
        if posicion < 0:
            posicion = 0
        despues = self.obtener_nodo(posicion)  # el nuevo va antes de este nodo
        nuevo = NodoDoble(item)
        antes = despues.anterior
        nuevo.anterior = antes
        nuevo.siguiente = despues
        antes.siguiente = nuevo
        despues.anterior = nuevo
        if posicion == 0:  # si va al inicio pasa a ser la cabeza
            self.cabeza = nuevo
        self.cantidad += 1
        return nuevo

    def eliminar_nodo(self, nodo):  # quita ese nodo de la lista y regresa su item
        if self.cantidad == 1:
            self.cabeza = None
        else:
            nodo.anterior.siguiente = nodo.siguiente
            nodo.siguiente.anterior = nodo.anterior
            if nodo is self.cabeza:
                self.cabeza = nodo.siguiente
        nodo.anterior = None
        nodo.siguiente = None
        self.cantidad -= 1
        return nodo.item

    def eliminar_en(self, posicion):  # quita el nodo de esa posicion y regresa su item, o None
        nodo = self.obtener_nodo(posicion)
        if nodo is None:
            return None
        return self.eliminar_nodo(nodo)

    def obtener_nodo(self, posicion):  # regresa el nodo en esa posicion (empieza en 0) o None
        if posicion < 0 or posicion >= self.cantidad:
            return None
        actual = self.cabeza
        i = 0
        while i < posicion:
            actual = actual.siguiente
            i += 1
        return actual

    def mostrar(self):  # imprime una vuelta completa, uno por renglon
        if self.is_empty():
            print("La lista esta vacia")
            return
        actual = self.cabeza
        i = 0
        while i < self.cantidad:
            print(actual.item)
            actual = actual.siguiente
            i += 1

    def is_empty(self):  # dice si la lista esta vacia
        return self.cantidad == 0

    def size(self):  # dice cuantos elementos hay
        return self.cantidad
