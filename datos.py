"""
datos.py — Datos de las canciones (2.1 del PDF)
Responsable: Brandon
Estructura:  Lista ligada (la biblioteca). El diccionario es la única excepción permitida.
Se conecta:  cancion.py, main.py

RECORDATORIO: no usar list.append/pop, sort(), sorted(), set ni collections.deque.
Usar las clases de estructuras/.
"""
from cancion import Cancion
from estructuras.lista_ligada import ListaLigada

# TODO (Brandon): llenar con al menos 30 canciones {id: {nombre, artista, album, genero, duracion}}
# TODO (Brandon): duración en segundos; meter repetidos (tres "Callaita", mismo artista, mismo álbum)
# TODO (Brandon): ids en orden revuelto para que el árbol no quede chueco
CANCIONES = {
}


def cargar_canciones():
    """Regresa la biblioteca: una ListaLigada con un objeto Cancion por cada canción."""
    # TODO (Brandon): recorrer el diccionario, crear cada Cancion y meterla a la lista ligada
    raise NotImplementedError("Brandon")


def mostrar_biblioteca(biblioteca):
    """Imprime todas las canciones de la biblioteca (opción 1 del menú)."""
    # TODO (Brandon): recorrer la lista ligada e imprimir cada canción
    raise NotImplementedError("Brandon")
