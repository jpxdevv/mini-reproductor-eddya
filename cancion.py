"""
cancion.py — La clase Cancion
=============================
Responsable: Brandon
Qué hace:    Define la clase Cancion que usan TODOS los demás archivos.
             Ya está completa (Paso 0 del plan). Si alguien necesita cambiarla,
             avisa en el grupo antes.
Estructura:  Ninguna (es el dato que guardan todas las estructuras).
Se conecta:  datos.py, busqueda.py, playlist.py, reproductor.py, favoritos.py,
             ordenamiento.py, main.py
"""


class Cancion:
    def __init__(self, id, nombre, artista, album, genero, duracion):
        self.id = id
        self.nombre = nombre
        self.artista = artista
        self.album = album
        self.genero = genero
        self.duracion = duracion  # en segundos, para poder ordenar

    def __str__(self):
        m, s = divmod(self.duracion, 60)
        return f"[{self.id}] {self.nombre} - {self.artista} ({self.album}) {m}:{s:02d}"
