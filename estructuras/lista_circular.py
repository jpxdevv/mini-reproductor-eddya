# Lista ligada circular (sencilla)
# --------------------------------
# HECHA PARA EL PROYECTO. Escrita a mano, sin listas de Python ni librerias.
# Usa el Nodo del curso (nodo.py: item, siguiente). El siguiente del ultimo
# nodo es la cabeza, asi que nunca se llega a None.
from nodo import Nodo


class ListaCircular:
    def __init__(self):
        self.final = None   # ultimo nodo; la cabeza es self.final.siguiente
        self.cantidad = 0

    def empty(self):  # vacia la lista por completo
        self.final = None
        self.cantidad = 0

    def cabeza(self):  # regresa el primer nodo o None
        if self.is_empty():
            return None
        return self.final.siguiente

    def insertar_inicio(self, item):  # agrega al principio
        nuevo = Nodo(item)
        if self.is_empty():  # un solo nodo se apunta a si mismo
            nuevo.siguiente = nuevo
            self.final = nuevo
        else:
            nuevo.siguiente = self.final.siguiente
            self.final.siguiente = nuevo
        self.cantidad += 1

    def insertar_final(self, item):  # agrega al final
        self.insertar_inicio(item)  # se mete al principio...
        self.final = self.final.siguiente  # ...y se recorre el final un lugar: queda como ultimo

    def eliminar(self, item):  # quita la primera aparicion de item, regresa True si lo encontro
        if self.is_empty():
            return False
        anterior = self.final
        actual = self.final.siguiente
        i = 0
        while i < self.cantidad and actual.item is not item:
            anterior = actual
            actual = actual.siguiente
            i += 1
        if i == self.cantidad:  # dio la vuelta y no estaba
            return False
        if self.cantidad == 1:
            self.final = None
        else:
            anterior.siguiente = actual.siguiente
            if actual is self.final:
                self.final = anterior
        self.cantidad -= 1
        return True

    def mostrar(self):  # imprime una vuelta completa
        if self.is_empty():
            print("La lista esta vacia")
            return
        actual = self.final.siguiente
        i = 0
        while i < self.cantidad:
            print(actual.item)
            actual = actual.siguiente
            i += 1

    def is_empty(self):  # dice si la lista esta vacia
        return self.cantidad == 0

    def size(self):  # dice cuantos elementos hay
        return self.cantidad
