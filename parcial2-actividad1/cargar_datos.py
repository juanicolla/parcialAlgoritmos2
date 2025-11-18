from pokemon import Pokemon

def obtener_pokemons():
    lista = [
        Pokemon("Bulbasaur", 1, ["planta", "veneno"], ["fuego", "hielo", "psiquico"], False, False),
        Pokemon("Charmander", 4, ["fuego"], ["agua", "tierra", "roca"], False, False),
        Pokemon("Squirtle", 7, ["agua"], ["electrico", "planta"], False, False),
        Pokemon("Jolteon", 135, ["electrico"], ["tierra"], False, False),
        Pokemon("Lycanroc", 745, ["roca"], ["acero", "agua", "lucha", "tierra"], False, False),
        Pokemon("Tyrantrum", 697, ["roca", "dragon"], ["acero", "lucha", "tierra", "hada"], False, False),
        Pokemon("Gengar", 94, ["fantasma", "veneno"], ["psiquico", "tierra", "fantasma"], True, False),
    ]
    return lista
