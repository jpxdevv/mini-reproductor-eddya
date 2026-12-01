from nodo import Nodo
class Cola:
    def __init__(self):
        self.cola = None # primer nodo este es el que llego primero se pone none si esta vacio.
        self.final = None # ultimo nodo,
        self.cantidad = 0

    def empty(self): # vacia la cola por completo
        self.cola = None
        self.final = None
        self.cantidad = 0

    def enqueue(self, item): # agrega un elemento al final
        nuevo = Nodo(item) # creamos un nuevo nodo.
        if self.is_empty(): # si esta vacia el nuevo es el primero y el ultimo
            self.cola = nuevo
        else:
            self.final.siguiente = nuevo # el ultimo actual apunta al nuevo
        self.final = nuevo
        self.cantidad += 1

    def dequeue(self): # saca y regresa el primer elemento
        if self.is_empty():
            return None
        first = self.cola.item
        self.cola = self.cola.siguiente # el primero pasa a ser el siguiente
        self.cantidad -= 1
        if self.is_empty(): # si ya no quedan nodos
            self.final = None
        return first

    def front(self): # consulta el primer elemento sin sacarlo
        if self.is_empty():
            return None
        return self.cola.item

    def is_empty(self): # dice si la cola esta vacia
        return self.cantidad == 0

    def size(self): # dice cuantos elementos hay
        return self.cantidad
