def mostrar_mst(mst):
    for u, v, p in mst:
        print(u, "->", v, ":", p)

def mostrar_camino(camino, peso):
    print(" -> ".join(camino), "| Peso:", peso)
