"""
ordenamiento.py — Ordenamiento de canciones (2.7 del PDF)
Responsable: Chris
Algoritmo:   Merge sort sobre una copia (la biblioteca no cambia).
Se conecta:  cancion.py, datos.py, main.py (opcion 10)
"""
from cancion import Cancion
from estructuras.lista_ligada import ListaLigada


class Ordenador:
    """Ordena las canciones por nombre, artista o duracion."""

    def ordenar(self, canciones, clave):
        """Regresa una copia ordenada de las canciones segun la clave."""
        copia = ListaLigada()
        actual = canciones.primero()
        while actual is not None:
            copia.insertar_final(actual.item)
            actual = actual.siguiente
        return self._merge_sort(copia, clave)

    def _valor(self, cancion, clave):
        if clave == 1:
            return cancion.nombre.lower()
        if clave == 2:
            return cancion.artista.lower()
        return cancion.duracion

    def _merge_sort(self, lista, clave):
        n = lista.size()
        if n <= 1:
            return lista
        mitad = n // 2
        izq = ListaLigada()
        der = ListaLigada()
        actual = lista.primero()
        i = 0
        while actual is not None:
            if i < mitad:
                izq.insertar_final(actual.item)
            else:
                der.insertar_final(actual.item)
            i += 1
            actual = actual.siguiente
        return self._mezclar(self._merge_sort(izq, clave),
                             self._merge_sort(der, clave), clave)

    def _mezclar(self, a, b, clave):
        resultado = ListaLigada()
        x = a.primero()
        y = b.primero()
        while x is not None and y is not None:
            if self._valor(x.item, clave) <= self._valor(y.item, clave):
                resultado.insertar_final(x.item)
                x = x.siguiente
            else:
                resultado.insertar_final(y.item)
                y = y.siguiente
        while x is not None:
            resultado.insertar_final(x.item)
            x = x.siguiente
        while y is not None:
            resultado.insertar_final(y.item)
            y = y.siguiente
        return resultado

    def menu_ordenar(self, biblioteca):
        """Submenu: 1. Por nombre, 2. Por artista, 3. Por duracion."""
        if biblioteca is None:
            print("La biblioteca todavia no esta cargada.")
            return
        print("\n--- Ordenar canciones ---")
        print("1. Por nombre")
        print("2. Por artista")
        print("3. Por duracion")
        print("0. Volver")
        op = input("Opcion: ").strip()
        if op == "0":
            return
        if op not in ("1", "2", "3"):
            print("Opcion invalida.")
            return
        self.ordenar(biblioteca, int(op)).mostrar()
