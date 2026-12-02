"""
main.py — Menú principal (2.9 del PDF)
Responsable: Chris
Qué hace:    Carga las canciones, crea los objetos de cada quien y muestra el menú.
             Si una opción todavía no está hecha, dice "Pendiente: lo hace <Nombre>".
Se conecta:  todos los archivos.

RECORDATORIO: no usar list.append/pop, sort(), sorted(), set ni collections.deque.
Usar las clases de estructuras/.
"""
from datos import cargar_canciones, mostrar_biblioteca
from busqueda import Buscador
from playlist import Playlist
from reproductor import Reproductor
from favoritos import Favoritos
from ordenamiento import Ordenador


def elegir_cancion():
    """Pide un ID y regresa esa canción de la biblioteca (la usan todos los menús)."""
    # TODO (Chris): pedir el ID con try/except y buscarlo en la biblioteca
    if biblioteca is None:
        print("La biblioteca todavía no está cargada.")
        return None
    try:
        id = int(input("ID de la canción: ").strip())
    except ValueError:
        print("ID inválido.")
        return None
    actual = biblioteca.primero()
    while actual is not None:
        if actual.item.id == id:
            return actual.item
        actual = actual.siguiente
    print("No existe una canción con ese ID.")
    return None


def agregar_a_cola():
    # TODO (Chris): elegir una canción y pasársela a reproductor.agregar_a_cola
    cancion = elegir_cancion()
    if cancion is not None:
        reproductor.agregar_a_cola(cancion)
        print("Agregada a la cola.")


def agregar_siguiente():
    # TODO (Chris): elegir una canción y pasársela a reproductor.agregar_siguiente
    cancion = elegir_cancion()
    if cancion is not None:
        reproductor.agregar_siguiente(cancion)
        print("Agregada para sonar a continuación.")


def mostrar_menu():
    print("=" * 41)
    print("        DJ - El Sonidero de LCC")
    print("=" * 41)
    print()
    print("1. Mostrar biblioteca")
    print("2. Buscar canción")
    print("3. Crear lista de reproducción")
    print("4. Mostrar lista de reproducción")
    print("5. Reproducir")
    print("6. Agregar a cola")
    print("7. Agregar a siguiente (inmediato)")
    print("8. Favoritos")
    print("9. Historial")
    print("10. Ordenar canciones")
    print("11. Reproducción aleatoria")
    print("0. Salir")


# TODO (Chris): si la playlist está vacía al reproducir, llenarla con 10 aleatorias
def reproducir():
    if biblioteca is not None and playlist.esta_vacia():
        playlist.llenar_aleatorio(biblioteca, 10)
    reproductor.menu_reproduccion()


biblioteca = None
try:
    biblioteca = cargar_canciones()
except NotImplementedError as quien:
    print(f"Pendiente: cargar_canciones() lo hace {quien}")

buscador = Buscador(biblioteca)
playlist = Playlist()
reproductor = Reproductor(playlist)
favoritos = Favoritos()
ordenador = Ordenador()

OPCIONES = {
    1: lambda: mostrar_biblioteca(biblioteca),
    2: buscador.menu_busqueda,
    3: lambda: playlist.menu_playlist(biblioteca, elegir_cancion),
    4: playlist.mostrar,
    5: reproducir,
    6: agregar_a_cola,
    7: agregar_siguiente,
    8: lambda: favoritos.menu_favoritos(reproductor, elegir_cancion),
    9: lambda: reproductor.mostrar_historial(10),
    10: lambda: ordenador.menu_ordenar(biblioteca),
    11: playlist.alternar_aleatorio,
}

if __name__ == "__main__":
    while True:
        mostrar_menu()
        try:
            opcion = int(input("Seleccione una opción: "))
        except ValueError:
            print("Escribe un número válido.\n")
            continue
        if opcion == 0:
            print("¡Hasta luego!")
            break
        if opcion not in OPCIONES:
            print("Opción no válida.\n")
            continue
        try:
            OPCIONES[opcion]()
        except NotImplementedError as quien:
            print(f"Pendiente: lo hace {quien}")
        print()
