from cola import *

class ArbolNodo:
    def __init__(self, valor):
        self.valor = valor
        self.izquierdo = None
        self.derecho = None

class BinaryTree:
    def __init__(self):
        self.raiz = None


def preorden(raiz):
    if raiz is not None:
        print(raiz.valor, end=" ")
        preorden(raiz.izquierdo)
        preorden(raiz.derecho)

def inorden(raiz):
    if raiz is not None:
        inorden(raiz.izquierdo)
        print(raiz.valor, end=" ")
        inorden(raiz.derecho)

def postorden(raiz):
    if raiz is not None:
        postorden(raiz.izquierdo)
        postorden(raiz.derecho)
        print(raiz.valor, end=" ")


def recorrido_por_niveles(raiz):
    if raiz is None:
        return

    cola = Cola()
    cola.enqueue(raiz)

    while not cola.is_empty():
        actual = cola.dequeue()
        print(actual.valor, end=" ")

        if actual.izquierdo is not None:
            cola.enqueue(actual.izquierdo)

        if actual.derecho is not None:
            cola.enqueue(actual.derecho)


def insertar(raiz, valor):
    if raiz is None:
        return ArbolNodo(valor)

    if valor < raiz.valor:
        raiz.izquierdo = insertar(raiz.izquierdo, valor)
    elif valor > raiz.valor:
        raiz.derecho = insertar(raiz.derecho, valor)

    return raiz
