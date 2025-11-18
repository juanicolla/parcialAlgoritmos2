from collections import deque

class Nodo:
    def __init__(self, dato):
        self.dato = dato
        self.izq = None
        self.der = None


class Arbol:
    def __init__(self, clave):
        self.raiz = None
        self.clave = clave

    def _valor(self, pokemon):
        if self.clave == "tipo":
            return pokemon.tipos[0] 
        return getattr(pokemon, self.clave)

    def insertar(self, pokemon):
        def _insertar(nodo, pokemon):
            if nodo is None:
                return Nodo(pokemon)

            if self._valor(pokemon) < self._valor(nodo.dato):
                nodo.izq = _insertar(nodo.izq, pokemon)
            else:
                nodo.der = _insertar(nodo.der, pokemon)
            return nodo

        self.raiz = _insertar(self.raiz, pokemon)


    def buscar_numero(self, numero):
        nodo = self.raiz
        while nodo:
            if numero == nodo.dato.numero:
                return nodo.dato
            nodo = nodo.izq if numero < nodo.dato.numero else nodo.der
        return None

    def buscar_nombre_proximidad(self, texto):
        resultado = []

        def _buscar(nodo):
            if nodo:
                if texto.lower() in nodo.dato.nombre.lower():
                    resultado.append(nodo.dato)
                _buscar(nodo.izq)
                _buscar(nodo.der)

        _buscar(self.raiz)
        return resultado

    def inorden(self):
        lista = []

        def _inorden(nodo):
            if nodo:
                _inorden(nodo.izq)
                lista.append(nodo.dato)
                _inorden(nodo.der)

        _inorden(self.raiz)
        return lista

    def por_niveles(self):
        if not self.raiz:
            return []

        cola = deque([self.raiz])
        resultado = []

        while cola:
            nodo = cola.popleft()
            resultado.append(nodo.dato)
            if nodo.izq:
                cola.append(nodo.izq)
            if nodo.der:
                cola.append(nodo.der)

        return resultado

    def pokemons_por_tipo(self, tipo):
        resultado = []

        def _buscar(nodo):
            if nodo:
                if tipo in nodo.dato.tipos:
                    resultado.append(nodo.dato)
                _buscar(nodo.izq)
                _buscar(nodo.der)

        _buscar(self.raiz)
        return resultado

    def debiles_a(self, lista_tipos):
        resultado = []

        def _buscar(nodo):
            if nodo:
                if any(t in nodo.dato.debilidades for t in lista_tipos):
                    resultado.append(nodo.dato)
                _buscar(nodo.izq)
                _buscar(nodo.der)

        _buscar(self.raiz)
        return resultado

    def contar_por_tipo(self):
        contador = {}

        def _contar(nodo):
            if nodo:
                for t in nodo.dato.tipos:
                    contador[t] = contador.get(t, 0) + 1
                _contar(nodo.izq)
                _contar(nodo.der)

        _contar(self.raiz)
        return contador

    def contar_mega(self):
        c = 0

        def _contar(nodo):
            nonlocal c
            if nodo:
                if nodo.dato.mega:
                    c += 1
                _contar(nodo.izq)
                _contar(nodo.der)

        _contar(self.raiz)
        return c

    def contar_gigamax(self):
        c = 0

        def _contar(nodo):
            nonlocal c
            if nodo:
                if nodo.dato.gigamax:
                    c += 1
                _contar(nodo.izq)
                _contar(nodo.der)

        _contar(self.raiz)
        return c
