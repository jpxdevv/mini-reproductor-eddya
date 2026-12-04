"""
datos.py — Datos de las canciones (2.1 del PDF)
Responsable: Brandon
Estructura:  Lista ligada (la biblioteca).
Base de datos: SQLite (canciones.db), creada a partir de canciones.sql.
Se conecta:  cancion.py, main.py
"""
import os
import sqlite3

from cancion import Cancion
from estructuras.lista_ligada import ListaLigada

CARPETA = os.path.dirname(os.path.abspath(__file__))
BASE_DE_DATOS = os.path.join(CARPETA, "canciones.db")
SCRIPT_SQL = os.path.join(CARPETA, "canciones.sql")


def crear_base_de_datos():
    # crea canciones.db ejecutando canciones.sql (la tabla y los insert de las canciones)
    with open(SCRIPT_SQL, encoding="utf-8") as archivo:
        script = archivo.read()
    conexion = sqlite3.connect(BASE_DE_DATOS)
    conexion.executescript(script)
    conexion.commit()
    conexion.close()


def cargar_canciones():
    # se conecta a la base de datos, hace la consulta y regresa una linked list con las canciones
    conexion = sqlite3.connect(BASE_DE_DATOS)
    cursor = conexion.cursor()
    cursor.execute("SELECT name FROM sqlite_master WHERE type = 'table' AND name = 'canciones'")
    if cursor.fetchone() is None:  # la primera vez (o si la base quedo vacia) se crea la tabla
        crear_base_de_datos()

    biblioteca = ListaLigada()
    cursor.execute("SELECT id, nombre, artista, album, genero, duracion FROM canciones")
    for id_cancion, nombre, artista, album, genero, duracion in cursor:  # una fila por cancion
        biblioteca.insertar_final(Cancion(id_cancion, nombre, artista, album, genero, duracion))
    cursor.close()
    conexion.close()
    return biblioteca


def mostrar_biblioteca(biblioteca):
   #opcion 1 del menu
    if biblioteca is None or biblioteca.is_empty():
        print("La biblioteca está vacía.")
        return
    print("\n--- Biblioteca ---")
    biblioteca.mostrar()
