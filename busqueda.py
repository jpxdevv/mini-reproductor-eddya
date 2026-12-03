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


class _EntradaClave:
    def __init__(self, clave, cancion):
        self.clave = clave
        self.canciones = ListaLigada()
        self.canciones.insertar_final(cancion)


class ArbolBusqueda:
    # cada nodo tiene clave 

    def __init__(self):
        self.arbol = BinaryTree()

    def insertar(self, clave, cancion):
        #Mete la canción con dicha clave si la clave ya existe la agrega a la lista de ese nodo
        clave_norm = clave.strip().lower()
        self.arbol.raiz = self._insertar_nodo(self.arbol.raiz, clave_norm, cancion)

    def _insertar_nodo(self, nodo, clave, cancion):
        if nodo is None:
            return ArbolNodo(_EntradaClave(clave, cancion))

        if clave < nodo.valor.clave:
            nodo.izquierdo = self._insertar_nodo(nodo.izquierdo, clave, cancion)
        elif clave > nodo.valor.clave:
            nodo.derecho = self._insertar_nodo(nodo.derecho, clave, cancion)
        else:
            nodo.valor.canciones.insertar_final(cancion)

        return nodo

    def buscar(self, clave):
        #Regresa la lista de canciones con esa clave
        clave_norm = clave.strip().lower()
        actual = self.arbol.raiz
        while actual is not None:
            if clave_norm == actual.valor.clave:
                return actual.valor.canciones
            if clave_norm < actual.valor.clave:
                actual = actual.izquierdo
            else:
                actual = actual.derecho
        return None

    def inorden(self):
        #arbol en orden alfabético
        self._inorden_nodo(self.arbol.raiz)

    def _inorden_nodo(self, nodo):
        if nodo is None:
            return
        self._inorden_nodo(nodo.izquierdo)
        nodo.valor.canciones.mostrar()
        self._inorden_nodo(nodo.derecho)


class Buscador:
    #3 arboless y menu de busqueda

    def __init__(self, biblioteca):
        self.por_nombre = ArbolBusqueda()
        self.por_artista = ArbolBusqueda()
        self.por_album = ArbolBusqueda()

        if biblioteca is None:
            return

        actual = biblioteca.primero()
        while actual is not None:
            cancion = actual.item
            self.por_nombre.insertar(cancion.nombre, cancion)
            self._insertar_artistas(cancion)
            self.por_album.insertar(cancion.album, cancion)
            actual = actual.siguiente

    def _insertar_artistas(self, cancion):
        # si la cancion tiene varios artistas separados por coma ("Neton Vega, Fuerza Regida")
        # la metemos una vez por cada artista para que buscar a cualquiera de ellos la encuentre
        artista = ""
        for letra in cancion.artista + ",":
            if letra == ",":
                if artista.strip() != "":
                    self.por_artista.insertar(artista, cancion)
                artista = ""
            else:
                artista += letra

    def buscar(self, criterio, texto):
        #busca coincidencias
        if criterio == 1:
            return self.por_nombre.buscar(texto)
        if criterio == 2:
            return self.por_artista.buscar(texto)
        if criterio == 3:
            return self.por_album.buscar(texto)
        return None

    def menu_busqueda(self):
       #Busca segun lo que se pide
        while True:
            print("\n--- Buscar canción ---")
            print("1. Buscar por nombre")
            print("2. Buscar por artista")
            print("3. Buscar por álbum")
            print("0. Volver")
            op = input("Opción: ").strip()

            if op == "0":
                return
            if op not in ("1", "2", "3"):
                print("Opción inválida.")
                continue

            criterio = int(op)
            texto = input("Texto a buscar: ").strip()
            if texto == "":
                print("No se encontró")
                continue

            resultados = self.buscar(criterio, texto)
            if resultados is None or resultados.is_empty():
                print("No se encontró")
            else:
                resultados.mostrar()
