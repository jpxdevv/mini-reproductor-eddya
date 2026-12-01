# Nodo doble
# ----------
# HECHO PARA EL PROYECTO. Es la pieza de la lista doble, la lista doble
# circular y la deque. Tiene anterior y siguiente.


class NodoDoble:
    def __init__(self, item):
        self.item = item        # el dato que guarda el nodo
        self.anterior = None    # nodo de atras
        self.siguiente = None   # nodo de adelante
