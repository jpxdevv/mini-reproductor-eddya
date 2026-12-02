"""
ordenamiento.py — Ordenamiento de canciones (2.7 del PDF)
Responsable: Chris
Algoritmo:   Merge sort sobre una copia (la biblioteca no cambia).
Se conecta:  cancion.py, datos.py, main.py (opción 10)

RECORDATORIO: no usar sort() ni sorted() (ni list.append/pop, set o collections.deque).
"""
from estructuras.lista_ligada import ListaLigada


class Ordenador:
    """Ordena las canciones por nombre, artista o duración."""

    def ordenar(self, canciones, clave):
        """Regresa una copia ordenada de las canciones según la clave
        (1 nombre, 2 artista, 3 duración)."""
        copia = ListaLigada()
        actual = canciones.cabeza
        while actual is not None:
            copia.agregar(actual.valor)
            actual = actual.siguiente
        return self._merge_sort(copia, clave)

    def _valor(self, cancion, clave):
        if clave == 1:
            return cancion.nombre.lower()
        if clave == 2:
            return cancion.artista.lower()
        return cancion.duracion

    def _longitud(self, lista):
        n = 0
        actual = lista.cabeza
        while actual is not None:
            n += 1
            actual = actual.siguiente
        return n

    def _merge_sort(self, lista, clave):
        n = self._longitud(lista)
        if n <= 1:
            return lista
        mitad = n // 2
        izq = ListaLigada()
        der = ListaLigada()
        actual = lista.cabeza
        i = 0
        while actual is not None:
            if i < mitad:
                izq.agregar(actual.valor)
            else:
                der.agregar(actual.valor)
            i += 1
            actual = actual.siguiente
        return self._mezclar(self._merge_sort(izq, clave),
                             self._merge_sort(der, clave), clave)

    def _mezclar(self, a, b, clave):
        resultado = ListaLigada()
        x = a.cabeza
        y = b.cabeza
        while x is not None and y is not None:
            if self._valor(x.valor, clave) <= self._valor(y.valor, clave):
                resultado.agregar(x.valor)
                x = x.siguiente
            else:
                resultado.agregar(y.valor)
                y = y.siguiente
        while x is not None:
            resultado.agregar(x.valor)
            x = x.siguiente
        while y is not None:
            resultado.agregar(y.valor)
            y = y.siguiente
        return resultado

    def menu_ordenar(self, biblioteca):
        """Submenú: 1. Por nombre, 2. Por artista, 3. Por duración."""
        if biblioteca is None:
            print("La biblioteca todavía no está cargada.")
            return
        print("\n--- Ordenar canciones ---")
        print("1. Por nombre")
        print("2. Por artista")
        print("3. Por duración")
        print("0. Volver")
        op = input("Opción: ").strip()
        if op == "0":
            return
        if op not in ("1", "2", "3"):
            print("Opción inválida.")
            return
        ordenadas = self.ordenar(biblioteca, int(op))
        actual = ordenadas.cabeza
        while actual is not None:
            print(actual.valor)
            actual = actual.siguiente
