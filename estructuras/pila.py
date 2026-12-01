from nodo import Nodo


class Pila:
    def __init__(self):
        self.pila = None # el nodo de arriba es el mas reciente
        self.cantidad = 0

    def empty(self): #
        self.pila = None
        self.cantidad = 0

    def push(self, item): # agrega un elemento arriba
        nuevo = Nodo(item)
        nuevo.siguiente = self.pila # el nuevo apunta al que estaba arriba
        self.pila = nuevo # ahora el nuevo es el de arriba
        self.cantidad += 1

    def pop(self): # sacamos y regresamos el ultimo
        if self.is_empty():
            return None
        last = self.pila.item
        self.pila = self.pila.siguiente # el de arriba pasa a ser el siguiente
        self.cantidad -= 1
        return last

    def top(self): # solo consulta el ultimo elemento sin sacarlo
        if self.is_empty():
            return None
        return self.pila.item

    def is_empty(self): # dice si la pila esta vacia
        return self.cantidad == 0

    def size(self): # dice cuantos elementos hay
        return self.cantidad
