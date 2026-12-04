"""
main.py — Menu principal (2.9 del PDF)
Responsable: Chris
Que hace:    Carga las canciones, crea los objetos de cada quien y muestra el menu.
Se conecta:  todos los archivos.
"""
from datos import cargar_canciones, mostrar_biblioteca
from busqueda import Buscador
from playlist import Playlist
from reproductor import Reproductor
from favoritos import Favoritos
from ordenamiento import Ordenador


def elegir_cancion():
    """Pide un ID y regresa esa cancion de la biblioteca (la usan todos los menus)."""
    if biblioteca is None:
        print("La biblioteca todavia no esta cargada.")
        return None
    try:
        id = int(input("ID de la cancion: ").strip())
    except ValueError:
        print("ID invalido.")
        return None
    actual = biblioteca.primero()
    while actual is not None:
        if actual.item.id == id:
            return actual.item
        actual = actual.siguiente
    print("No existe una cancion con ese ID.")
    return None


def agregar_a_cola():
    cancion = elegir_cancion()
    if cancion is not None:
        reproductor.agregar_a_cola(cancion)
        print("Agregada a la cola.")


def agregar_siguiente():
    cancion = elegir_cancion()
    if cancion is not None:
        reproductor.agregar_siguiente(cancion)
        print("Agregada para sonar a continuacion.")


def mostrar_menu():
    print("=" * 41)
    print("        DJ - El Sonidero de LCC")
    print("=" * 41)
    print()
    print("1. Mostrar biblioteca")
    print("2. Buscar cancion")
    print("3. Crear lista de reproduccion")
    print("4. Mostrar lista de reproduccion")
    print("5. Reproducir")
    print("6. Agregar a cola")
    print("7. Agregar a siguiente (inmediato)")
    print("8. Favoritos")
    print("9. Historial")
    print("10. Ordenar canciones")
    print("11. Reproduccion aleatoria")
    print("0. Salir")


def reproducir():
    if biblioteca is not None and playlist.esta_vacia():
        playlist.llenar_aleatorio(biblioteca, 10)
    reproductor.menu_reproduccion()


biblioteca = cargar_canciones()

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
            opcion = int(input("Seleccione una opcion: "))
        except ValueError:
            print("Escribe un numero valido.\n")
            continue
        if opcion == 0:
            print("¡Hasta luego!")
            break
        if opcion not in OPCIONES:
            print("Opcion no valida.\n")
            continue
        OPCIONES[opcion]()
        print()
