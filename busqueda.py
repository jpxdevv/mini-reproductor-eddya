"""
busqueda.py — Búsqueda de canciones (2.6 del PDF)
Responsable: Brandon
Estructura:  Árbol binario de búsqueda (adaptar estructuras/algoritmotreequeue.py), uno por
             nombre, otro por artista y otro por álbum. Cada nodo guarda una lista ligada.
Se conecta:  cancion.py, datos.py, main.py (opción 2)

RECORDATORIO: no usar list.append/pop, sort(), sorted(), set ni collections.deque.
Usar las clases de estructuras/.
"""
from cancion import Cancion
from estructuras.lista_ligada import ListaLigada
from estructuras.algoritmotreequeue import ArbolNodo, BinaryTree


class ArbolBusqueda:
    """Árbol de búsqueda: cada nodo tiene una clave y la lista de canciones con esa clave."""

    def __init__(self):
        # TODO (Brandon): empezar con la raíz vacía
        pass

    def insertar(self, clave, cancion):
        """Mete la canción con esa clave. Si la clave ya existe, la agrega a la lista de ese nodo."""
        # TODO (Brandon): pasar la clave a minúsculas y bajar por el árbol (menor izq, mayor der)
        # TODO (Brandon): si la clave ya existe no crear otro nodo, agregar a su lista
        raise NotImplementedError("Brandon")

    def buscar(self, clave):
        """Regresa la lista de canciones con esa clave, o None."""
        # TODO (Brandon): bajar por el árbol comparando claves
        raise NotImplementedError("Brandon")

    def inorden(self):
        """Imprime todo el árbol en orden alfabético."""
        # TODO (Brandon): recorrido inorden como el del curso
        raise NotImplementedError("Brandon")


class Buscador:
    """Junta los tres árboles y el submenú de búsqueda."""

    def __init__(self, biblioteca):
        # TODO (Brandon): crear por_nombre, por_artista y por_album
        # TODO (Brandon): recorrer la biblioteca y meter cada canción en los tres árboles
        pass

    def buscar(self, criterio, texto):
        """criterio: 1 nombre, 2 artista, 3 álbum. Regresa la lista de coincidencias o None."""
        # TODO (Brandon): escoger el árbol según el criterio y buscar
        raise NotImplementedError("Brandon")

    def menu_busqueda(self):
        """Submenú: 1. Buscar por nombre, 2. Buscar por artista, 3. Buscar por álbum."""
        # TODO (Brandon): mostrar el submenú, pedir el texto y mostrar TODAS las coincidencias
        # TODO (Brandon): si no hay, decir "No se encontró" sin tronar
        raise NotImplementedError("Brandon")
