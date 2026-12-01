"""
favoritos.py — Lista de favoritos (2.4 del PDF)
Responsable: Chris
Estructura:  Árbol binario de búsqueda por ID (adaptar estructuras/algoritmotreequeue.py).
Se conecta:  cancion.py, playlist.py, reproductor.py, main.py (opción 8)

RECORDATORIO: no usar list.append/pop, sort(), sorted(), set ni collections.deque.
Usar las clases de estructuras/.
"""
from cancion import Cancion
from playlist import Playlist
from estructuras.algoritmotreequeue import ArbolNodo, BinaryTree


class Favoritos:
    """Favoritos sin repetidos, guardados en un árbol por ID."""

    def __init__(self):
        # TODO (Chris): empezar con el árbol vacío
        pass

    def agregar(self, cancion):
        """Agrega a favoritos; si ya estaba, avisa y regresa False."""
        # TODO (Chris): buscar el ID primero; si no está, insertarlo en el árbol
        raise NotImplementedError("Chris")

    def eliminar(self, id):
        """Quita de favoritos la canción con ese ID."""
        # TODO (Chris): eliminar del árbol (revisar el caso de un nodo con dos hijos)
        raise NotImplementedError("Chris")

    def mostrar(self):
        """Muestra los favoritos."""
        # TODO (Chris): recorrido inorden
        raise NotImplementedError("Chris")

    def como_playlist(self):
        """Regresa una Playlist con los favoritos para reproducirlos como lista normal."""
        # TODO (Chris): recorrer el árbol y agregar cada canción a una Playlist nueva
        raise NotImplementedError("Chris")

    def menu_favoritos(self, reproductor, elegir_cancion):
        """Submenú: agregar, eliminar, mostrar y reproducir favoritos."""
        # TODO (Chris): mostrar el submenú; "reproducir" usa reproductor.cargar_lista(...)
        raise NotImplementedError("Chris")
