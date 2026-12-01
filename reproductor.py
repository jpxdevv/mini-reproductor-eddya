"""
reproductor.py — Reproductor, cola e historial (2.2.2, 2.3 y 2.5 del PDF)
Responsable: Sebas
Estructuras: Deque (cola de reproducción y "agregar a siguiente") y Pila (historial).
Se conecta:  cancion.py, playlist.py, favoritos.py, main.py (opciones 5, 6, 7 y 9)

RECORDATORIO: no usar list.append/pop, sort(), sorted(), set ni collections.deque.
Usar las clases de estructuras/.
"""
from cancion import Cancion
from estructuras.deque import Deque
from estructuras.pila import Pila


class Reproductor:
    """Decide qué canción suena: primero la cola, luego la playlist."""

    def __init__(self, playlist):
        # TODO (Sebas): guardar la playlist y crear la cola (deque), el historial (pila) y la actual
        pass

    def reproducir(self):
        """Imprime "Reproduciendo: ..." y guarda la canción en el historial."""
        # TODO (Sebas): imprimir la actual y apilarla en el historial
        raise NotImplementedError("Sebas")

    def siguiente(self):
        """Pasa a la siguiente: primero la cola; si está vacía, la playlist."""
        # TODO (Sebas): sacar de la cola o pedirle la siguiente a la playlist; si no hay, "Fin de la lista"
        raise NotImplementedError("Sebas")

    def anterior(self):
        """Regresa a la canción anterior de la playlist."""
        # TODO (Sebas): pedirle la anterior a la playlist
        raise NotImplementedError("Sebas")

    def cancion_actual(self):
        """Muestra la canción que está sonando."""
        # TODO (Sebas): imprimir la actual
        raise NotImplementedError("Sebas")

    def agregar_a_cola(self, cancion):
        """Agrega la canción al final de la cola."""
        # TODO (Sebas): insertar al final de la deque
        raise NotImplementedError("Sebas")

    def agregar_siguiente(self, cancion):
        """Agrega la canción para que suene inmediatamente después."""
        # TODO (Sebas): insertar al frente de la deque
        raise NotImplementedError("Sebas")

    def mostrar_cola(self):
        """Muestra la cola de reproducción."""
        # TODO (Sebas): imprimir la deque
        raise NotImplementedError("Sebas")

    def cargar_lista(self, playlist):
        """Cambia la playlist que se reproduce (Chris la usa para favoritos)."""
        # TODO (Sebas): cambiar la playlist
        raise NotImplementedError("Sebas")

    def mostrar_historial(self, n):
        """Muestra las últimas n canciones sin vaciar el historial."""
        # TODO (Sebas): recorrer la pila sin perder nada (usar una pila auxiliar)
        raise NotImplementedError("Sebas")

    def menu_reproduccion(self):
        """Submenú: reproducir, siguiente, anterior, ver actual, cola, repetir y aleatorio."""
        # TODO (Sebas): mostrar el submenú y llamar al método de cada opción
        raise NotImplementedError("Sebas")
