# Deque (doble cola)
# ------------------
# HECHA PARA EL PROYECTO. El profe la explico en clase y pidio implementarla,
# pero no la reviso (seccion 3 del PDF). Se escribio a mano, sin listas de
# Python, sin collections.deque y sin librerias.
#
# Se puede insertar y sacar por los dos extremos en O(1) porque cada nodo
# tiene anterior y siguiente.
#
# Uso en el proyecto: cola de reproduccion y "agregar a siguiente" (reproductor.py).
from nodo_doble import NodoDoble


class Deque:
    def __init__(self):
        self.frente = None  # primer nodo, el que sale primero
        self.final = None   # ultimo nodo
        self.cantidad = 0

    def empty(self):  # vacia la deque por completo
        self.frente = None
        self.final = None
        self.cantidad = 0

    def insertar_frente(self, item):  # agrega adelante de todos
        nuevo = NodoDoble(item)
        if self.is_empty():
            self.final = nuevo
        else:
            nuevo.siguiente = self.frente
            self.frente.anterior = nuevo
        self.frente = nuevo
        self.cantidad += 1

    def insertar_final(self, item):  # agrega atras de todos
        nuevo = NodoDoble(item)
        if self.is_empty():
            self.frente = nuevo
        else:
            nuevo.anterior = self.final
            self.final.siguiente = nuevo
        self.final = nuevo
        self.cantidad += 1

    def eliminar_frente(self):  # saca y regresa el de adelante, o None si esta vacia
        if self.is_empty():
            return None
        sale = self.frente
        self.frente = sale.siguiente
        if self.frente is None:  # si ya no quedan, tampoco hay final
            self.final = None
        else:
            self.frente.anterior = None
        self.cantidad -= 1
        return sale.item

    def eliminar_final(self):  # saca y regresa el de atras, o None si esta vacia
        if self.is_empty():
            return None
        sale = self.final
        self.final = sale.anterior
        if self.final is None:  # si ya no quedan, tampoco hay frente
            self.frente = None
        else:
            self.final.siguiente = None
        self.cantidad -= 1
        return sale.item

    def ver_frente(self):  # consulta el de adelante sin sacarlo
        if self.is_empty():
            return None
        return self.frente.item

    def ver_final(self):  # consulta el de atras sin sacarlo
        if self.is_empty():
            return None
        return self.final.item

    def mostrar(self):  # imprime de adelante hacia atras, uno por renglon
        if self.is_empty():
            print("La cola esta vacia")
            return
        actual = self.frente
        while actual is not None:
            print(actual.item)
            actual = actual.siguiente

    def is_empty(self):  # dice si la deque esta vacia
        return self.cantidad == 0

    def size(self):  # dice cuantos elementos hay
        return self.cantidad
