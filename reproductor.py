"""
reproductor.py — Reproductor, cola e historial (2.2.2, 2.3 y 2.5 del PDF)
Responsable: Sebastian 
Estructuras: Deque (cola de reproducción y "agregar a siguiente") y Pila (historial).
Se conecta:  cancion.py, playlist.py, favoritos.py, main.py (opciones 5, 6, 7 y 9)

RECORDATORIO: no usar list.append/pop, sort(), sorted(), set ni collections.deque.
Usar las clases de estructuras/.
"""
from cancion import Cancion
from estructuras.deque import Deque
from estructuras.pila import Pila


class Reproductor:
    """Decide qué canción suena: primero la cola, luego la playlist."""

    def __init__(self, playlist):
        self.playlist = playlist  # la lista que se esta reproduciendo 
        self.cola = Deque()       # cola de reproduccion: final = agregar a cola, frente = agregar a siguiente
        self.historial = Pila()   # lo ultimo que sono queda arriba
        self.actual = None        # la cancion que esta sonando, None si todavia no suena nada
        self.de_la_cola = False   # True si la actual salio de la cola y no de la playlist

    def reproducir(self):
        """Imprime "Reproduciendo: ..." y guarda la canción en el historial."""
        if not self.de_la_cola:  # suena la actual de la playlist (respeta "seleccionar" y aleatorio)
            self.actual = self.playlist.cancion_actual()
       
        if self.actual is None and not self.cola.is_empty():  # sin playlist, usamos la cola
            self.actual = self.cola.eliminar_frente()
            self.de_la_cola = True
        if self.actual is None:
            print("No hay nada para reproducir. Agrega canciones a la lista o a la cola.")
            return
        print(f"Reproduciendo: {self.actual}")
      
        self.historial.push(self.actual)  # cada cancion que suena se apila en el historial

    def siguiente(self):
        """Pasa a la siguiente: primero la cola; si está vacía, la playlist."""
        if not self.cola.is_empty():  # la cola tiene prioridad sobre la playlist
            self.actual = self.cola.eliminar_frente()  # sale de la cola al reproducirse
            self.de_la_cola = True
        elif self.playlist.esta_vacia():
            self.actual = None
        else:  # sin cola, la playlist avanza (respeta repetir y aleatorio)
            self.actual = self.playlist.siguiente()
            self.de_la_cola = False
        if self.actual is None:
            print("Fin de la lista")
            return
        self.reproducir()

    def anterior(self):
        """Regresa a la canción anterior de la playlist."""
        if self.playlist.esta_vacia():
            print("No hay canción anterior")
            return
        if self.de_la_cola:  # venia de la cola: regresamos a donde se quedo la playlist
            self.actual = self.playlist.cancion_actual()
        else:
            self.actual = self.playlist.anterior()
        self.de_la_cola = False
        if self.actual is None:
            print("No hay canción anterior")
            return
        self.reproducir()

    def cancion_actual(self):
        """Muestra la canción que está sonando."""
        if self.actual is None:
            print("No está sonando ninguna canción")
        else:
            print(f"Sonando: {self.actual}")
        if not self.cola.is_empty():  # si hay cola, decimos cual sigue sin sacarla
            print(f"Sigue en la cola: {self.cola.ver_frente()}")
        return self.actual

    def agregar_a_cola(self, cancion):
        """Agrega la canción al final de la cola."""
        if cancion is None:
            return
        self.cola.insertar_final(cancion)  # se forma atras: respeta el orden en que llegaron

    def agregar_siguiente(self, cancion):
        """Agrega la canción para que suene inmediatamente después."""
        if cancion is None:
            return
        self.cola.insertar_frente(cancion)  # se mete adelante de todos: suena despues de la actual

    def mostrar_cola(self):
        """Muestra la cola de reproducción."""
        print("Cola de reproducción:")
        self.cola.mostrar()  # de adelante hacia atras; si esta vacia lo avisa

    def cargar_lista(self, playlist):
        """ Cambia la playlist que se reproduce (Chris la usa para favoritos)."""
        self.playlist = playlist
        self.actual = None  # para que al reproducir empiece desde la nueva lista
        self.de_la_cola = False
        print(" lista cargada. Usa 'Reproducir' para empezar.")

    def mostrar_historial(self, n):
        """Muestra las últimas n canciones sin vaciar el historial."""
        if self.historial.is_empty():
            print("Todavía no se ha reproducido ninguna canción")
            return
        print(f"Últimas {n} canciones (la más reciente primero):")
        auxiliar = Pila()
        i = 0
        while i < n and not self.historial.is_empty():  # sacamos, imprimimos y guardamos en la auxiliar
            cancion = self.historial.pop()
            print(f"{i + 1}. {cancion}")
            auxiliar.push(cancion)
            i += 1
        while not auxiliar.is_empty():  # las regresamos: quedan en el mismo orden que antes
            self.historial.push(auxiliar.pop())

    def menu_reproduccion(self):
        """Submenú: reproducir, siguiente, anterior, ver actual, cola, repetir y aleatorio."""
        while True:
            print()
            print("--- Reproducción ---")
            print("1. Reproducir")
            print("2. Siguiente")
            print("3. Anterior")
            print("4. Ver canción actual")
            print("5. Ver cola")
            print("6. Repetir (prender/apagar)")
            print("7. Aleatorio (prender/apagar)")
            print("8. Ver historial")
            print("0. Regresar")
            try:
                opcion = int(input("seleccione una opción: "))
            except ValueError:
                print("escribe un número válido.")
                continue
            if opcion == 0:
                return
            
            elif opcion == 1:
                self.reproducir()
            elif opcion == 2:
                self.siguiente()
            elif opcion == 3:
                self.anterior()
            elif opcion == 4:
                self.cancion_actual()
            elif opcion == 5:
                self.mostrar_cola()
            elif opcion == 6:
                if self.playlist.alternar_repetir():
                    print("repetir: encendido")
                else:
                    print("repetir: apagado")
            elif opcion == 7:
                self.playlist.alternar_aleatorio()
                if self.playlist.aleatorio is not None:  # la playlist guarda la lista revuelta o None
                    print("aleatorio: encendido")
                else:
                    print("aleatorio: apagado ")
            elif opcion == 8:
                self.mostrar_historial(10)
            else:
                print("opción no valida.")