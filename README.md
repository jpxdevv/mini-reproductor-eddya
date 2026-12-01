# Mini-reproductor — DJ El Sonidero de LCC

Proyecto final de **Estructura de Datos y Algoritmos**: un mini-reproductor de música en terminal.
Tiene biblioteca, búsqueda, lista de reproducción, cola, "agregar a siguiente", favoritos, historial, ordenamiento y aleatorio.
Todo funciona con **nuestras estructuras de datos**, no con las de Python.

**Entrega: 3 y 4 de diciembre** · Exposición: máximo 10 minutos · El profe elige al azar quién presenta y quién explica

## Cómo correrlo

```bash
python3 main.py
```

El menú abre desde el primer día. Lo que todavía no está hecho dice `Pendiente: lo hace <Nombre>`.

## Quién hace qué

| Integrante | Archivos | Estructuras | Tareas |
|---|---|---|---|
| **Brandon** | `cancion.py`, `datos.py`, `busqueda.py` | Lista ligada, Árbol binario de búsqueda ×3 | Datos de canciones y búsqueda por nombre, artista y álbum |
| **Juan Pablo** | `playlist.py` | Lista doble circular | Lista de reproducción, repetir y aleatorio |
| **Sebas** | `reproductor.py` | Deque, Pila | Cola, "agregar a siguiente", historial y reproductor |
| **Chris** | `favoritos.py`, `ordenamiento.py`, `main.py` | Árbol binario de búsqueda (por ID), Merge sort / quicksort | Favoritos, ordenamiento, menú principal y documento LaTeX |

Busca los `# TODO (Tu nombre)` en tus archivos: ahí dice lo que te toca.

## `estructuras/`

| Archivo | Origen |
|---|---|
| `nodo.py`, `pila.py`, `cola.py`, `algoritmotreequeue.py` (árbol) | De clase, copiadas **sin modificar** |
| `lista_ligada.py` (sencilla), `lista_doble.py`, `lista_circular.py`, `lista_doble_circular.py`, `deque.py`, `nodo_doble.py` | Hechas para el proyecto |

> No editen `estructuras/` sin avisar. Cada estructura tiene que usarse en al menos una funcionalidad.

## Checklists

### Brandon
- [ ] `datos.py` con al menos 30 canciones (con repetidos: tres "Callaita", mismo artista, mismo álbum)
- [ ] `cargar_canciones()` y `mostrar_biblioteca()`
- [ ] `ArbolBusqueda`: `insertar`, `buscar`, `inorden`
- [ ] `Buscador` con tres árboles y `menu_busqueda()`
- [ ] Probar que "callaita" muestre las tres

### Juan Pablo
- [ ] `agregar`, `eliminar`, `mostrar`, `mover`, `seleccionar`
- [ ] `cancion_actual`, `siguiente`, `anterior`
- [ ] Repetir y aleatorio (sin tocar el orden original)
- [ ] `llenar_aleatorio` con 10 canciones
- [ ] `menu_playlist()`

### Sebas
- [ ] `agregar_a_cola` (final) y `agregar_siguiente` (frente)
- [ ] `reproducir`, `siguiente`, `anterior`, `cancion_actual`
- [ ] `mostrar_historial` sin vaciar la pila
- [ ] `menu_reproduccion()`
- [ ] Probar: cola A, B, C + X como siguiente da X, A, B, C

### Chris
- [ ] `Favoritos`: `agregar` (sin repetidos), `eliminar`, `mostrar`, `como_playlist`, `menu_favoritos`
- [ ] `Ordenador`: `ordenar` y `menu_ordenar`
- [ ] `main.py`: `elegir_cancion` e integrar todo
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
