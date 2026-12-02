"""
ordenamiento.py — Ordenamiento de canciones (2.7 del PDF)
Responsable: SEBAS
Algoritmo:   Merge sort o quicksort del curso, sobre una copia (la biblioteca no cambia).
Se conecta:  cancion.py, datos.py, main.py (opción 10)

RECORDATORIO: no usar sort() ni sorted() (ni list.append/pop, set o collections.deque).
"""
from cancion import Cancion
from estructuras.lista_ligada import ListaLigada


class Ordenador:
    """Ordena las canciones por nombre, artista o duración."""

    def ordenar(self, canciones, clave):
        """Regresa una copia ordenada de las canciones según la clave."""
        # TODO SEBAS: copiar las canciones y ordenarlas con el algoritmo del curso
        raise NotImplementedError("Sebas")

    def menu_ordenar(self, biblioteca):
        """Submenú: 1. Por nombre, 2. Por artista, 3. Por duración."""
        # TODO SEBAS: mostrar el submenú, ordenar e imprimir el resultado
        raise NotImplementedError("Sebas")
