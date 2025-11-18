from cargar_datos import cargar_grafo
from utils import mostrar_mst, mostrar_camino

g = cargar_grafo()

mst_c3po = g.mst("C-3PO")
mst_yoda = g.mst("Yoda")
mst_leia = g.mst("Leia")

print("MST desde C-3PO")
mostrar_mst(mst_c3po)

print("\nMST desde Yoda")
mostrar_mst(mst_yoda)

print("\nMST desde Leia")
mostrar_mst(mst_leia)

max_ep, pares = g.max_aristas()
print("\nMáximo de episodios compartidos:", max_ep)
print("Pares:")
for a, b in pares:
    print(a, "-", b)

print("\nCamino mínimo C-3PO a R2-D2")
camino, peso = g.camino_minimo("C-3PO", "R2-D2")
mostrar_camino(camino, peso)

print("\nCamino mínimo Yoda a Darth Vader")
camino, peso = g.camino_minimo("Yoda", "Darth Vader")
mostrar_camino(camino, peso)

print("\nPersonajes que aparecen en los nueve episodios:")
print(g.personajes_en_nueve())
