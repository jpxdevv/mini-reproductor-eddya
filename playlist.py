"""
playlist.py — Lista de reproducción (2.2, 2.2.1, 2.2.2 y 2.8 del PDF)
Responsable: Juan Pablo
Estructura:  Lista doblemente ligada circular (estructuras/lista_doble_circular.py).
Se conecta:  cancion.py, datos.py, reproductor.py, favoritos.py, main.py (opciones 3, 4 y 11)

RECORDATORIO: no usar list.append/pop, sort(), sorted(), set ni collections.deque.
Usar las clases de estructuras/.
"""
import random

from cancion import Cancion
from estructuras.lista_doble_circular import ListaDobleCircular


class Playlist:
    """Lista de reproducción con canción actual, repetir y aleatorio."""

    def __init__(self):
        # TODO (Juan Pablo): crear la lista, la canción actual, repetir y la lista aleatoria
        pass

    def esta_vacia(self):
        """Regresa True si no hay canciones."""
        # TODO (Juan Pablo): revisar si la lista está vacía
        raise NotImplementedError("Juan Pablo")

    def agregar(self, cancion):
        """Agrega una canción al final."""
        # TODO (Juan Pablo): insertar al final; si era la primera, que sea la actual
        raise NotImplementedError("Juan Pablo")

    def eliminar(self, id):
        """Quita la canción con ese ID."""
        # TODO (Juan Pablo): buscarla y quitarla; si era la actual, mover la actual a la siguiente
        raise NotImplementedError("Juan Pablo")

    def mostrar(self):
        """Muestra la lista y marca con > la actual."""
        # TODO (Juan Pablo): recorrer una vuelta completa imprimiendo cada canción
        raise NotImplementedError("Juan Pablo")

    def mover(self, origen, destino):
        """Cambia una canción de lugar."""
        # TODO (Juan Pablo): quitarla de la posición origen y meterla en destino
        raise NotImplementedError("Juan Pablo")

    def seleccionar(self, posicion):
        """Pone como actual la canción de esa posición."""
        # TODO (Juan Pablo): buscar la posición y moverle la actual
        raise NotImplementedError("Juan Pablo")

    def cancion_actual(self):
        """Regresa la canción que está sonando."""
        # TODO (Juan Pablo): regresar la actual
        raise NotImplementedError("Juan Pablo")

    def siguiente(self):
        """Avanza a la siguiente canción; regresa None si se acabó y no está en repetir."""
        # TODO (Juan Pablo): avanzar; respetar repetir y el modo aleatorio
        raise NotImplementedError("Juan Pablo")

    def anterior(self):
        """Regresa a la canción anterior."""
        # TODO (Juan Pablo): retroceder; respetar repetir y el modo aleatorio
        raise NotImplementedError("Juan Pablo")

    def alternar_repetir(self):
        """Prende o apaga repetir."""
        # TODO (Juan Pablo): cambiar repetir y regresar cómo quedó
        raise NotImplementedError("Juan Pablo")

    def llenar_aleatorio(self, biblioteca, n=10):
        """Si la lista está vacía, mete n canciones al azar sin repetir."""
        # TODO (Juan Pablo): escoger canciones al azar de la biblioteca sin repetir
        raise NotImplementedError("Juan Pablo")

    def alternar_aleatorio(self):
        """Prende o apaga el aleatorio SIN modificar el orden original."""
        # TODO (Juan Pablo): al prender, armar una segunda lista revuelta; al apagar, regresar a la original
        raise NotImplementedError("Juan Pablo")

    def menu_playlist(self, biblioteca, elegir_cancion):
        """Submenú: agregar, eliminar, mover, seleccionar y mostrar."""
        # TODO (Juan Pablo): mostrar el submenú y llamar al método de cada opción
        raise NotImplementedError("Juan Pablo")
