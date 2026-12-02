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
        self.lista = ListaDobleCircular()  # aqui viven las canciones
        self.actual = None                 # nodo de la que esta sonando
        self.repetir = False               # empieza apagado
        self.aleatorio = None              # lista revuelta, None si esta apagado

    def esta_vacia(self):
        """Regresa True si no hay canciones."""
        return self.lista.is_empty()

    def agregar(self, cancion):
        """Agrega una canción al final."""
        if self.aleatorio is not None:  # si cambia la playlist, apagamos el aleatorio
            self.alternar_aleatorio()
        nodo = self.lista.insertar_final(cancion)
        if self.actual is None:  # si era la primera, pasa a ser la actual
            self.actual = nodo

    def eliminar(self, id):
        """Quita la canción con ese ID."""
        if self.aleatorio is not None:  # si cambia la playlist, apagamos el aleatorio
            self.alternar_aleatorio()

        # 1. busca el nodo dando vuelta a la lista hasta encontrarlo
        encontrado = self.buscar_nodo(id)
        if encontrado is None:  # no esta en la playlist
            print("Esa cancion no esta en la playlist")
            return False

        # 2. si borramos la que esta sonando, la actual pasa a la siguiente
        if encontrado is self.actual:
            if self.lista.size() == 1:  # era la unica, se queda sin actual
                self.actual = None
            else:
                self.actual = encontrado.siguiente

        # 3. ya la quitamos de la lista
        self.lista.eliminar_nodo(encontrado)
        return True

    def mostrar(self):
        """Muestra la lista y marca con -> la actual."""
        if self.esta_vacia():
            print("La playlist esta vacia")
            return
        nodo = self.lista.cabeza
        i = 0
        while i < self.lista.size():  # una sola vuelta, si no se cicla para siempre
            marca = "->" if nodo is self.actual else "  "
            print(f"{marca} {i}. {nodo.item}")
            nodo = nodo.siguiente
            i += 1

    def mover(self, origen, destino):
        """Cambia una canción de lugar."""
        if self.aleatorio is not None:  # si cambia la playlist, apagamos el aleatorio
            self.alternar_aleatorio()
        era_actual = self.actual is self.lista.obtener_nodo(origen)  # se mueve la que esta sonando?
        cancion = self.lista.eliminar_en(origen)    # paso A: la sacamos
        if cancion is None:                         # la posicion no existe
            print("Esa posicion no existe")
            return False
        nuevo = self.lista.insertar_en(destino, cancion)  # paso B: la metemos y guardamos el nodo nuevo
        if era_actual:                              # si era la actual, apuntamos al nodo nuevo
            self.actual = nuevo
        return True

    def seleccionar(self, posicion):
        """Pone como actual la canción de esa posición."""
        nodo = self.lista.obtener_nodo(posicion)  # buscamos el nodo de esa posicion
        if nodo is None:                          # la posicion no existe
            print("Esa posicion no existe")
            return False
        self.actual = nodo                        # ahora esa es la que suena
        return True

    def cancion_actual(self):
        """Regresa la canción que está sonando."""
        if self.actual is None:  # playlist vacia: no hay nada sonando
            return None
        return self.actual.item  # el nodo guarda la cancion en .item

    def siguiente(self):
        """Avanza a la siguiente canción; regresa None si se acabó y no está en repetir."""
        if self.actual is None:                 # playlist vacia: no hay nada que avanzar
            return None
        if self.actual is self.lista_activa().ultimo() and not self.repetir:  # se acabo y no hay repetir
            return None
        self.actual = self.actual.siguiente     # avanzamos (del ultimo vuelve al primero)
        return self.actual.item

    def anterior(self):
        """Regresa a la canción anterior."""
        if self.actual is None:                 # playlist vacia
            return None
        if self.actual is self.lista_activa().cabeza and not self.repetir:  # estamos en la primera y no hay repetir
            return None
        self.actual = self.actual.anterior      # retrocedemos (de la primera vuelve a la ultima)
        return self.actual.item

    def alternar_repetir(self):
        """Prende o apaga repetir."""
        self.repetir = not self.repetir
        return self.repetir  # regresa el nuevo estado

    def buscar_nodo(self, id):
        """Regresa el nodo de la playlist original con ese id, o None."""
        nodo = self.lista.cabeza
        i = 0
        while i < self.lista.size():  # una vuelta completa
            if nodo.item.id == id:
                return nodo
            nodo = nodo.siguiente
            i += 1
        return None

    def contiene(self, id):
        """Regresa True si la cancion con ese id ya esta en la playlist."""
        return self.buscar_nodo(id) is not None

    def lista_activa(self):
        """Regresa la lista revuelta si el aleatorio esta prendido, si no la original."""
        if self.aleatorio is not None:
            return self.aleatorio
        return self.lista

    def llenar_aleatorio(self, biblioteca, n=10):
        """Si la lista está vacía, mete n canciones al azar sin repetir."""
        if not self.esta_vacia():                           # solo se llena si esta vacia
            print("La playlist ya tiene canciones")
            return
        if n > biblioteca.size():                           # no se pueden pedir mas de las que hay
            n = biblioteca.size()
        while self.lista.size() < n:                        # hasta tener n canciones
            pos = random.randint(0, biblioteca.size() - 1)  # posicion al azar
            cancion = biblioteca.obtener(pos)               # la cancion de esa posicion
            if not self.contiene(cancion.id):               # si no esta repetida
                self.agregar(cancion)

    def alternar_aleatorio(self):
        """Prende o apaga el aleatorio SIN modificar el orden original."""
        if self.aleatorio is None:                      # estaba apagado, lo encendemos
            self.aleatorio = ListaDobleCircular()
            if self.actual is not None:                 # la que suena va primero
                self.aleatorio.insertar_final(self.actual.item)

            copia = ListaDobleCircular()                # el monton con las demas
            nodo = self.lista.cabeza
            i = 0
            while i < self.lista.size():
                if nodo is not self.actual:             # nos saltamos la que suena
                    copia.insertar_final(nodo.item)
                nodo = nodo.siguiente
                i += 1

            while not copia.is_empty():                 # barajamos: sacamos al azar del monton
                pos = random.randint(0, copia.size() - 1)
                self.aleatorio.insertar_final(copia.eliminar_en(pos))

            self.actual = self.aleatorio.cabeza         # ahora sonamos desde la revuelta
        else:                                           # estaba encendido, lo apagamos
            if self.actual is not None:                 # buscamos la que suena en la original
                self.actual = self.buscar_nodo(self.actual.item.id)
            self.aleatorio = None

    def menu_playlist(self, biblioteca, elegir_cancion):
        """Submenú: agregar, eliminar, mover, seleccionar y mostrar."""
        while True:
            print("\n--- Lista de reproduccion ---")
            print("1. Agregar cancion")
            print("2. Eliminar cancion")
            print("3. Mover cancion")
            print("4. Seleccionar cancion")
            print("5. Mostrar lista")
            print("0. Regresar")
            try:
                opcion = int(input("Opcion: "))
            except ValueError:                      # si escriben letras no truena
                print("Escribe un numero valido")
                continue

            if opcion == 0:                         # regresamos al menu principal
                break
            elif opcion == 1:
                cancion = elegir_cancion()          # chris le pregunta el id al usuario
                if cancion is not None:             # si el id existe
                    self.agregar(cancion)           # la metemos a la playlist
            elif opcion == 2:
                try:
                    id = int(input("ID de la cancion a eliminar: "))
                    self.eliminar(id)               # eliminar ya avisa si no esta
                except ValueError:
                    print("El ID debe ser un numero")
            elif opcion == 3:
                self.mostrar()                      # para que vea las posiciones
                try:
                    origen = int(input("Posicion de la cancion: "))
                    destino = int(input("Nueva posicion: "))
                    self.mover(origen, destino)
                except ValueError:
                    print("Las posiciones deben ser numeros")
            elif opcion == 4:
                self.mostrar()                      # para que vea las posiciones
                try:
                    posicion = int(input("Posicion: "))
                    self.seleccionar(posicion)
                except ValueError:
                    print("La posicion debe ser un numero")
            elif opcion == 5:
                self.mostrar()
            else:                                   # un numero que no esta en el menu
                print("Opcion no valida")
