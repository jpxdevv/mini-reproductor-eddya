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

CANCIONES = {
    42: {"nombre": "Suzuki", "artista": "Fuerza Regida", "album": "GTAVI: The Album", "genero": "Regional Mexicano", "duracion": 111},
    17: {"nombre": "Olimpo", "artista": "Neton Vega, Fuerza Regida", "album": "Olimpo", "genero": "Regional Mexicano", "duracion": 149},
    88: {"nombre": "ATRAVESAO", "artista": "Rey Quinto, Peso Pluma", "album": "ATRAVESAO", "genero": "Regional Mexicano", "duracion": 180},
    11: {"nombre": "BbY WOW", "artista": "KAROL G, Judeline, rusowsky", "album": "BbY WOW", "genero": "Pop Latino", "duracion": 225},
    101: {"nombre": "Callaita", "artista": "Bad Bunny, Tainy", "album": "Callaita", "genero": "Reggaeton", "duracion": 250},
    63: {"nombre": "King of Watches", "artista": "Omar Camacho", "album": "King of Watches", "genero": "Regional Mexicano", "duracion": 147},
    29: {"nombre": "OLIVIA LA FLAKA", "artista": "Natanael Cano, Tito Double P, Victor Mendivil, Ovi", "album": "OLIVIA LA FLAKA", "genero": "Regional Mexicano", "duracion": 336},
    95: {"nombre": "Ayúdame", "artista": "LOS DOS DE TAMAULIPAS", "album": "Ayúdame", "genero": "Regional Mexicano", "duracion": 161},
    5: {"nombre": "RIKI", "artista": "Neton Vega", "album": "RIKI", "genero": "Regional Mexicano", "duracion": 183},
    74: {"nombre": "Nalguita y Teta", "artista": "Neton Vega", "album": "Nalguita y Teta", "genero": "Regional Mexicano", "duracion": 187},
    36: {"nombre": "Pvta Luna", "artista": "Neton Vega", "album": "Pvta Luna", "genero": "Regional Mexicano", "duracion": 198},
    102: {"nombre": "Callaita", "artista": "Bad Bunny, Tainy", "album": "Callaita", "genero": "Reggaeton", "duracion": 250},
    51: {"nombre": "DEMENCIA", "artista": "Junior H, Gael Valenzuela", "album": "DEMENCIA", "genero": "Regional Mexicano", "duracion": 221},
    83: {"nombre": "Dandy Hats", "artista": "El Rabbanito", "album": "Dandy Hats", "genero": "Regional Mexicano", "duracion": 170},
    19: {"nombre": "Todo Lo Fue", "artista": "Lenin Ramírez", "album": "Todo Lo Fue", "genero": "Regional Mexicano", "duracion": 192},
    68: {"nombre": "caperuza", "artista": "Fuerza Regida", "album": "caperuza", "genero": "Regional Mexicano", "duracion": 179},
    24: {"nombre": "Volveré A Amar", "artista": "Valentín Elizalde", "album": "Volveré A Amar", "genero": "Banda", "duracion": 230},
    91: {"nombre": "Cuando No Era Cantante RMX - Remix", "artista": "El Bogueto, Anuel AA, Fuerza Regida, Yung Beef", "album": "Remix", "genero": "Reggaeton", "duracion": 327},
    3: {"nombre": "TU SANCHO", "artista": "Fuerza Regida", "album": "TU SANCHO", "genero": "Regional Mexicano", "duracion": 177},
    57: {"nombre": "La Formula", "artista": "El Rabbanito", "album": "La Formula", "genero": "Regional Mexicano", "duracion": 158},
    79: {"nombre": "Amanece", "artista": "Anuel AA, Haze", "album": "Amanece", "genero": "Reggaeton", "duracion": 190},
    103: {"nombre": "Callaita", "artista": "Bad Bunny, Tainy", "album": "Callaita", "genero": "Reggaeton", "duracion": 250},
    46: {"nombre": "Mar Azul", "artista": "Natanael Cano", "album": "Mar Azul", "genero": "Regional Mexicano", "duracion": 221},
    14: {"nombre": "MAÑA", "artista": "Clave Especial", "album": "MAÑA", "genero": "Regional Mexicano", "duracion": 121},
    61: {"nombre": "Polvo Rosita", "artista": "Lenin Ramírez", "album": "Polvo Rosita", "genero": "Regional Mexicano", "duracion": 159},
    98: {"nombre": "El Final De Nuestra Historia", "artista": "La Arrolladora Banda El Limón De Rene Camacho", "album": "El Final De Nuestra Historia", "genero": "Banda", "duracion": 195},
    32: {"nombre": "EXCESOS", "artista": "Fuerza Regida", "album": "EXCESOS", "genero": "Regional Mexicano", "duracion": 187},
    71: {"nombre": "Tus Mentiras - En Vivo", "artista": "Moy Bobadilla", "album": "Tus Mentiras - En Vivo", "genero": "Regional Mexicano", "duracion": 280},
    8: {"nombre": "Niña Mafia", "artista": "Victor Mendivil", "album": "Niña Mafia", "genero": "Regional Mexicano", "duracion": 219},
    54: {"nombre": "Te Estoy Correteando", "artista": "LATIN MAFIA, Fred again..", "album": "Te Estoy Correteando", "genero": "Alternativo", "duracion": 193},
    86: {"nombre": "Ya Borracho", "artista": "Herencia De Grandes", "album": "Ya Borracho", "genero": "Regional Mexicano", "duracion": 158},
    22: {"nombre": "FES", "artista": "Victor Mendivil, Omar Camacho", "album": "FES", "genero": "Regional Mexicano", "duracion": 183},
    65: {"nombre": "COQUETA", "artista": "Fuerza Regida, Grupo Frontera", "album": "COQUETA", "genero": "Regional Mexicano", "duracion": 241},
    39: {"nombre": "INCREIBLE", "artista": "Rey Quinto, Tito Double P", "album": "INCREIBLE", "genero": "Regional Mexicano", "duracion": 165},
    77: {"nombre": "Amor", "artista": "Emmanuel Cortes", "album": "Amor", "genero": "Regional Mexicano", "duracion": 199},
    12: {"nombre": "QUE ONDA", "artista": "Calle 24, Chino Pacas, Fuerza Regida", "album": "QUE ONDA", "genero": "Regional Mexicano", "duracion": 191},
    44: {"nombre": "4x4", "artista": "Omar Camacho, Victor Mendivil, Angel Almaguer, $HUPE", "album": "4x4", "genero": "Regional Mexicano", "duracion": 288},
    27: {"nombre": "La Magia de Conectar", "artista": "Eden Muñoz", "album": "La Magia de Conectar", "genero": "Regional Mexicano", "duracion": 160},
    58: {"nombre": "SUPERESTRELLA", "artista": "Aitana", "album": "SUPERESTRELLA", "genero": "Pop", "duracion": 183},
    31: {"nombre": "Tiroteo - Remix", "artista": "Marc Seguí, Rauw Alejandro, Pol Granch", "album": "Tiroteo - Remix", "genero": "Pop Latino", "duracion": 321},
    66: {"nombre": "Me Rehúso", "artista": "Danny Ocean", "album": "54+1", "genero": "Pop Latino", "duracion": 205},
    13: {"nombre": "Desvelado", "artista": "Bobby Pulido", "album": "Desvelado", "genero": "Regional Mexicano", "duracion": 221},
    49: {"nombre": "La Ciudad del Sol", "artista": "Omar Camacho, Oscar Maydon", "album": "La Ciudad del Sol", "genero": "Regional Mexicano", "duracion": 206},
    72: {"nombre": "FREESTYLE", "artista": "Hermanos Espinoza", "album": "FREESTYLE", "genero": "Regional Mexicano", "duracion": 336},
    26: {"nombre": "Oye Mi Amor - 2019 Remasterizado", "artista": "Maná", "album": "Dónde Jugarán Los Niños?", "genero": "Rock en Español", "duracion": 273},
}


def cargar_canciones():
    # regresa una linked list para las canciones
    biblioteca = ListaLigada()
    for id_cancion, info in CANCIONES.items():
        cancion = Cancion(
            id_cancion,
            info["nombre"],
            info["artista"],
            info["album"],
            info["genero"],
            info["duracion"],
        )
        biblioteca.insertar_final(cancion)
    return biblioteca


def mostrar_biblioteca(biblioteca):
   #opcion 1 del menu
    if biblioteca is None or biblioteca.is_empty():
        print("La biblioteca está vacía.")
        return
    print("\n--- Biblioteca ---")
    biblioteca.mostrar()
