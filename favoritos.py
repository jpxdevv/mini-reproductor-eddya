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
        self.arbol = BinaryTree()

    def _buscar(self, id):
        actual = self.arbol.raiz
        while actual is not None:
            if id == actual.valor.id:
                return actual
            if id < actual.valor.id:
                actual = actual.izquierdo
            else:
                actual = actual.derecho
        return None

    def agregar(self, cancion):
        """Agrega a favoritos; si ya estaba, avisa y regresa False."""
        # TODO (Chris): buscar el ID primero; si no está, insertarlo en el árbol
        if self._buscar(cancion.id) is not None:
            print("Esta canción ya está en la lista")
            return False
        self.arbol.raiz = self._insertar(self.arbol.raiz, cancion)
        return True

    def _insertar(self, nodo, cancion):
        if nodo is None:
            return ArbolNodo(cancion)
        if cancion.id < nodo.valor.id:
            nodo.izquierdo = self._insertar(nodo.izquierdo, cancion)
        else:
            nodo.derecho = self._insertar(nodo.derecho, cancion)
        return nodo

    def eliminar(self, id):
        """Quita de favoritos la canción con ese ID."""
        # TODO (Chris): eliminar del árbol (revisar el caso de un nodo con dos hijos)
        if self._buscar(id) is None:
            print("Esa canción no está en la lista")
            return False
        self.arbol.raiz = self._eliminar(self.arbol.raiz, id)
        return True

    def _eliminar(self, nodo, id):
        if nodo is None:
            return None
        if id < nodo.valor.id:
            nodo.izquierdo = self._eliminar(nodo.izquierdo, id)
        elif id > nodo.valor.id:
            nodo.derecho = self._eliminar(nodo.derecho, id)
        else:
            if nodo.izquierdo is None:
                return nodo.derecho
            if nodo.derecho is None:
                return nodo.izquierdo
            sucesor = nodo.derecho
            while sucesor.izquierdo is not None:
                sucesor = sucesor.izquierdo
            nodo.valor = sucesor.valor
            nodo.derecho = self._eliminar(nodo.derecho, sucesor.valor.id)
        return nodo

    def mostrar(self):
        """Muestra los favoritos."""
        # TODO (Chris): recorrido inorden
        if self.arbol.raiz is None:
            print("No hay favoritos")
            return
        self._mostrar_inorden(self.arbol.raiz)

    def _mostrar_inorden(self, nodo):
        if nodo is None:
            return
        self._mostrar_inorden(nodo.izquierdo)
        print(nodo.valor)
        self._mostrar_inorden(nodo.derecho)

    def como_playlist(self):
        """Regresa una Playlist con los favoritos para reproducirlos como lista normal."""
        # TODO (Chris): recorrer el árbol y agregar cada canción a una Playlist nueva
        lista = Playlist()
        self._inorden_playlist(self.arbol.raiz, lista)
        return lista

    def _inorden_playlist(self, nodo, lista):
        if nodo is None:
            return
        self._inorden_playlist(nodo.izquierdo, lista)
        lista.agregar(nodo.valor)
        self._inorden_playlist(nodo.derecho, lista)

    def _pedir_favorito(self):
        try:
            id = int(input("ID de la canción: ").strip())
        except ValueError:
            print("ID inválido.")
            return None
        nodo = self._buscar(id)
        if nodo is None:
            print("Esa canción no está en favoritos.")
            return None
        return nodo.valor

    def menu_favoritos(self, reproductor, elegir_cancion):
        """Submenú: agregar, eliminar, mostrar y reproducir favoritos."""
        # TODO (Chris): mostrar el submenú; "reproducir" usa reproductor.cargar_lista(...)
        while True:
            print("\n--- Favoritos ---")
            print("1. Agregar")
            print("2. Eliminar")
            print("3. Mostrar")
            print("4. Reproducir")
            print("5. Agregar a la cola")
            print("6. Agregar a siguiente")
            print("0. Volver")
            op = input("Opción: ").strip()

            if op == "1":
                cancion = elegir_cancion()
                if cancion is not None and self.agregar(cancion):
                    print("Agregada a favoritos.")
            elif op == "2":
                cancion = elegir_cancion()
                if cancion is not None and self.eliminar(cancion.id):
                    print("Eliminada de favoritos.")
            elif op == "3":
                self.mostrar()
            elif op == "4":
                if self.arbol.raiz is None:
                    print("No hay favoritos para reproducir.")
                else:
                    reproductor.cargar_lista(self.como_playlist())
            elif op == "5":
                cancion = self._pedir_favorito()
                if cancion is not None:
                    reproductor.agregar_a_cola(cancion)
                    print("Agregada a la cola.")
            elif op == "6":
                cancion = self._pedir_favorito()
                if cancion is not None:
                    reproductor.agregar_siguiente(cancion)
                    print("Agregada para sonar a continuación.")
            elif op == "0":
                return
            else:
                print("Opción inválida.")
            elif op == "0":
                return
            else:
                print("Opción inválida.")
