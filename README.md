# Mini-reproductor — DJ El Sonidero de LCC

Proyecto final de **Estructura de Datos y Algoritmos**: un mini-reproductor de música en terminal.
Tiene biblioteca, búsqueda, lista de reproducción, cola, "agregar a siguiente", favoritos, historial, ordenamiento y aleatorio.
Todo funciona con **nuestras estructuras de datos**, no con las de Python.

**Entrega: 3 y 4 de diciembre** · Exposición: máximo 10 minutos · El profe elige al azar quién presenta y quién explica

## Cómo correrlo

```bash
python3 main.py
```

## Quién hace qué

| Integrante | Archivos | Estructuras | Tareas |
|---|---|---|---|
| **Brandon** | `cancion.py`, `datos.py`, `busqueda.py` | Lista ligada, Árbol binario de búsqueda ×3 | Datos de canciones y búsqueda por nombre, artista y álbum |
| **Juan Pablo** | `playlist.py` | Lista doble circular | Lista de reproducción, repetir y aleatorio |
| **Sebas** | `reproductor.py` | Deque, Pila | Cola, "agregar a siguiente", historial y reproductor |
| **Chris** | `favoritos.py`, `ordenamiento.py`, `main.py` | Árbol binario de búsqueda (por ID), Merge sort | Favoritos, ordenamiento, menú principal y documento LaTeX |

## `estructuras/`

| Archivo | Origen |
|---|---|
| `nodo.py`, `pila.py`, `cola.py`, `algoritmotreequeue.py` (árbol) | De clase, copiadas **sin modificar** |
| `lista_ligada.py` (sencilla), `lista_doble.py`, `lista_circular.py`, `lista_doble_circular.py`, `deque.py`, `nodo_doble.py` | Hechas para el proyecto |

> No editen `estructuras/` sin avisar. Cada estructura tiene que usarse en al menos una funcionalidad.

## Checklists

### Brandon
- [x] `datos.py` con al menos 30 canciones (con repetidos: tres "Callaita", mismo artista, mismo álbum)
- [x] `cargar_canciones()` y `mostrar_biblioteca()`
- [x] `ArbolBusqueda`: `insertar`, `buscar`, `inorden`
- [x] `Buscador` con tres árboles y `menu_busqueda()`
- [x] Probar que "callaita" muestre las tres

### Juan Pablo
- [x] `agregar`, `eliminar`, `mostrar`, `mover`, `seleccionar`
- [x] `cancion_actual`, `siguiente`, `anterior`
- [x] Repetir y aleatorio (sin tocar el orden original)
- [x] `llenar_aleatorio` con 10 canciones
- [x] `menu_playlist()`

### Sebas
- [x] `agregar_a_cola` (final) y `agregar_siguiente` (frente)
- [x] `reproducir`, `siguiente`, `anterior`, `cancion_actual`
- [x] `mostrar_historial` sin vaciar la pila
- [x] `menu_reproduccion()`
- [x] Probar: cola A, B, C + X como siguiente da X, A, B, C

### Chris
- [x] `Favoritos`: `agregar` (sin repetidos), `eliminar`, `mostrar`, `como_playlist`, `menu_favoritos`
- [x] `Ordenador`: `ordenar` y `menu_ordenar`
- [x] `main.py`: `elegir_cancion` e integrar todo
- [ ] Documento en LaTeX con la plantilla del curso

## Calendario

| Fecha | Qué debe estar listo |
|---|---|
| **30 nov** | Repo creado, estructuras copiadas, `Cancion` subida |
| **1 dic** | Cada parte funcionando por separado |
| **2 dic** | Todo integrado y probado; cada quien con su parte del documento |
| **3 dic** | Documento entregado y ensayo de la exposición |

## Reglas del equipo

1. **No usar estructuras de Python** (`list.append`, `pop`, `sort()`, `sorted()`, `set`, `collections.deque`). La única excepción es el diccionario de `datos.py`.
2. **Cada estructura debe usarse al menos una vez.**
3. **Los cuatro deben poder explicar todo el código.**
4. No cambiar nombres de clases ni de métodos sin avisar.
5. Cada quien trabaja en su rama y en sus archivos. Ver [CONTRIBUTING.md](CONTRIBUTING.md).
