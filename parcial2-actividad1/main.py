from arbol import Arbol
from cargar_datos import obtener_pokemons

pokemons = obtener_pokemons()

arbol_nombre = Arbol("nombre")
arbol_numero = Arbol("numero")
arbol_tipo = Arbol("tipo")

for p in pokemons:
    arbol_nombre.insertar(p)
    arbol_numero.insertar(p)
    arbol_tipo.insertar(p)

print("Datos cargados correctamente.\n")

print("Buscar Pokémon número 135:")
p = arbol_numero.buscar_numero(135)
if p:
    p.mostrar()

print("Buscar por nombe 'gar':")
res = arbol_nombre.buscar_nombre_proximidad("gar")
for r in res:
    r.mostrar()

print("listado ascendente por número:")
for p in arbol_numero.inorden():
    print(p)

print("\nlistado por niveles (árbol por nombre):")
for p in arbol_nombre.por_niveles():
    print(p)

print("\nPokémon débiles a tipos de Jolteon, Lycanroc y Tyrantrum:")
tipos = ["electrico", "roca", "dragon"]
for p in arbol_nombre.debiles_a(tipos):
    print(p)

print("\nCantidad de Pokémon por tipo:")
print(arbol_nombre.contar_por_tipo())

print("\nCantidad con megaevolución:", arbol_nombre.contar_mega())

print("Cantidad con forma gigamax:", arbol_nombre.contar_gigamax())
