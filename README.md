# DJ - El Sonidero de LCC

Proyecto final de **Estructura de Datos y Algoritmos** (Universidad de Sonora).

Mini-reproductor de música que funciona desde la terminal. Tiene biblioteca, búsqueda, lista de reproducción, cola, "agregar a siguiente", favoritos, historial, ordenamiento y reproducción aleatoria.

Todo funciona con **las estructuras de datos implementadas en el curso**, no con las de Python: no se usa `list.append`, `pop` de listas, `sort()`, `sorted()`, `set` ni `collections.deque`. Las canciones se cargan desde una base de datos SQLite.

## Cómo correrlo

Requiere Python 3. No usa librerías externas: la base de datos es SQLite, que viene incluida en Python (`sqlite3`). La primera vez que se corre, se crea `canciones.db` a partir de `canciones.sql`.

```bash
python3 main.py
```

```
=========================================
        DJ - El Sonidero de LCC
=========================================

1. Mostrar biblioteca
2. Buscar canción
3. Crear lista de reproducción
4. Mostrar lista de reproducción
5. Reproducir
6. Agregar a cola
7. Agregar a siguiente (inmediato)
8. Favoritos
9. Historial
10. Ordenar canciones
11. Reproducción aleatoria
0. Salir
```

## Archivos

| Archivo | Qué hace |
|---|---|
| `main.py` | Menú principal: carga las canciones y llama a cada funcionalidad |
| `cancion.py` | Clase `Cancion` (id, nombre, artista, álbum, género, duración) |
| `canciones.sql` | Base de datos: tabla `canciones` con las 45 canciones |
| `datos.py` | Se conecta a la base de datos, consulta las canciones y arma la biblioteca |
| `busqueda.py` | Búsqueda por nombre, artista y álbum con árboles binarios de búsqueda |
| `playlist.py` | Lista de reproducción, repetir y reproducción aleatoria |
| `reproductor.py` | Reproductor, cola de reproducción, "agregar a siguiente" e historial |
| `favoritos.py` | Favoritos sin repetidos |
| `ordenamiento.py` | Ordenamiento por nombre, artista o duración con merge sort |
| `estructuras/` | Estructuras de datos del curso |
| `docs/` | Documento del proyecto en LaTeX y PDF |

## Tabla de integración de estructuras

| Estructura | Funcionalidad | Operaciones utilizadas |
|---|---|---|
| Lista ligada sencilla (`ListaLigada`) | Biblioteca de canciones; lista de coincidencias en cada nodo de búsqueda; copias del merge sort | `insertar_final`, `primero`, `obtener`, `mostrar`, `size`, `is_empty` |
| Lista doblemente ligada circular (`ListaDobleCircular`) | Lista de reproducción, repetir, reproducir lista, reproducción aleatoria y favoritos como playlist | `insertar_final`, `insertar_en`, `eliminar_nodo`, `eliminar_en`, `obtener_nodo`, `ultimo`, `size`, `is_empty` |
| Doble cola (`Deque`) | Cola de reproducción y "agregar a siguiente" | `insertar_final`, `insertar_frente`, `eliminar_frente`, `ver_frente`, `mostrar`, `is_empty` |
| Pila (`Pila`) | Historial de reproducción | `push`, `pop`, `is_empty` |
| Árbol binario de búsqueda (×3) | Búsqueda por nombre, artista y álbum | Insertar (con lista para claves repetidas), buscar, inorden |
| Árbol binario de búsqueda por ID | Favoritos sin repetidos | Buscar, insertar, eliminar (hoja, un hijo y dos hijos), inorden |

`nodo.py`, `pila.py`, `cola.py` y `algoritmotreequeue.py` son los vistos en clase, sin modificar (`cola.py` lo importa `algoritmotreequeue.py`). `nodo_doble.py`, `lista_ligada.py`, `lista_doble_circular.py` y `deque.py` se implementaron para el proyecto.

## Complejidad de las operaciones principales

`n` = canciones en la estructura, `h` = altura del árbol (≈ log n en promedio), `k` = canciones mostradas.

| Operación | Complejidad |
|---|---|
| Buscar por nombre, artista o álbum | O(h + k) |
| Agregar a la playlist | O(1) |
| Siguiente, anterior, repetir | O(1) |
| Eliminar, mover o seleccionar en la playlist | O(n) |
| Agregar a cola y agregar a siguiente | O(1) |
| Registrar en el historial | O(1) |
| Mostrar las últimas k del historial | O(k) |
| Agregar, eliminar o buscar favorito | O(h) |
| Ordenar (merge sort) | O(n log n) |

La explicación completa de las funcionalidades, los algoritmos, la complejidad y la evidencia de funcionamiento está en el documento del proyecto: [docs/Proyecto_final_DJ_Sonidero_LCC.pdf](docs/Proyecto_final_DJ_Sonidero_LCC.pdf) (fuente LaTeX en `docs/main.tex`).

## Equipo

| Integrante | Parte |
|---|---|
| Brandon Alejandro León Montaño ([@Maquibot8970](https://github.com/Maquibot8970)) | Datos de las canciones y búsqueda |
| Juan Pablo Pasos Silva ([@jpxdevv](https://github.com/jpxdevv)) | Lista de reproducción, repetir y aleatorio |
| Sebastián Morales Olea ([@Reczar11](https://github.com/Reczar11)) | Reproductor, cola e historial |
| Christian Villegas Márquez ([@chrisvillegas-code](https://github.com/chrisvillegas-code)) | Favoritos, ordenamiento y menú principal |
