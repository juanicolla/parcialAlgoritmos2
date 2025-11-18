class Grafo:
    def __init__(self):
        self.vertices = {}

    def agregar_vertice(self, nombre):
        if nombre not in self.vertices:
            self.vertices[nombre] = {}

    def agregar_arista(self, origen, destino, peso):
        self.agregar_vertice(origen)
        self.agregar_vertice(destino)
        self.vertices[origen][destino] = peso
        self.vertices[destino][origen] = peso

    def obtener_adyacentes(self, v):
        return self.vertices.get(v, {})

    def obtener_vertices(self):
        return list(self.vertices.keys())

    def peso_arista(self, a, b):
        return self.vertices[a].get(b, None)

    def mst(self, inicio):
        visitados = {inicio}
        aristas = []
        resultado = []
        for destino, peso in self.vertices[inicio].items():
            aristas.append((peso, inicio, destino))
        while aristas:
            aristas.sort()
            peso, u, v = aristas.pop(0)
            if v not in visitados:
                visitados.add(v)
                resultado.append((u, v, peso))
                for destino, p in self.vertices[v].items():
                    if destino not in visitados:
                        aristas.append((p, v, destino))
        return resultado

    def camino_minimo(self, inicio, fin):
        dist = {v: float("inf") for v in self.vertices}
        dist[inicio] = 0
        prev = {v: None for v in self.vertices}
        visitados = set()
        while len(visitados) < len(self.vertices):
            actual = min((v for v in self.vertices if v not in visitados), key=lambda x: dist[x])
            visitados.add(actual)
            for vecino, peso in self.vertices[actual].items():
                if dist[actual] + peso < dist[vecino]:
                    dist[vecino] = dist[actual] + peso
                    prev[vecino] = actual
        camino = []
        nodo = fin
        while nodo:
            camino.append(nodo)
            nodo = prev[nodo]
        camino.reverse()
        return camino, dist[fin]

    def max_aristas(self):
        maximo = 0
        pares = []
        for a in self.vertices:
            for b, p in self.vertices[a].items():
                if p > maximo:
                    maximo = p
                    pares = [(a, b)]
                elif p == maximo:
                    pares.append((a, b))
        return maximo, pares

    def personajes_en_nueve(self):
        r = []
        for p in self.vertices:
            total = 0
            for _, episodios in self.vertices[p].items():
                total += episodios
            if total >= 9:
                r.append(p)
        return r
