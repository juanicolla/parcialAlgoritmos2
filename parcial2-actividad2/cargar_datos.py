from grafo import Grafo
from personajes import PERSONAJES
import random

def cargar_grafo():
    g = Grafo()
    for p in PERSONAJES:
        g.agregar_vertice(p)
    for a in PERSONAJES:
        for b in PERSONAJES:
            if a != b and random.random() < 0.25:
                g.agregar_arista(a, b, random.randint(1, 9))
    return g

