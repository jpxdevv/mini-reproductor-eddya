# Paquete de estructuras de datos.
#
# Los archivos del curso (nodo.py, pila.py, cola.py, algoritmotreequeue.py) se
# copiaron SIN MODIFICAR y se importan entre si con "from nodo import Nodo" o
# "from cola import *". Para que esos imports funcionen desde la raiz del
# proyecto, agregamos esta carpeta a la ruta de busqueda de Python.
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
