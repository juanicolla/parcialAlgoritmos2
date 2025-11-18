class Pokemon:
    def __init__(self, nombre, numero, tipos, debilidades, mega, gigamax):
        self.nombre = nombre
        self.numero = numero
        self.tipos = tipos
        self.debilidades = debilidades
        self.mega = mega
        self.gigamax = gigamax

    def mostrar(self):
        print(f"Nombre: {self.nombre}")
        print(f"Número: {self.numero}")
        print(f"Tipos: {', '.join(self.tipos)}")
        print(f"Debilidades: {', '.join(self.debilidades)}")
        print(f"Mega Evolución: {self.mega}")
        print(f"Gigamax: {self.gigamax}")
        print("----------------------------------")

    def __str__(self):
        return f"{self.numero} - {self.nombre}"
