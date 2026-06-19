

NUM_CIDADES = 30

CONEXOES = [
(0, 1, 45, 3), (0, 2, 60, 8), (0, 3, 75, 12), (1, 2, 20, 2), (1, 4, 55, 6),
(2, 3, 35, 4), (2, 5, 40, 5), (3, 6, 80, 10), (4, 5, 15, 1), (4, 7, 90, 14),
(5, 6, 30, 3), (5, 8, 50, 7), (6, 9, 65, 9), (7, 8, 25, 2), (7, 10, 70, 11),
(8, 9, 45, 5), (8, 11, 60, 8), (9, 12, 85, 13), (10, 11, 15, 1), (10, 13, 50, 6),
(11, 12, 40, 4), (11, 14, 55, 7), (12, 15, 75, 10), (13, 14, 30, 3), (13, 16, 65, 9),
(14, 15, 35, 4), (14, 17, 45, 6), (15, 18, 90, 15), (16, 17, 20, 2), (16, 19, 55, 8),
(17, 18, 40, 5), (17, 20, 60, 9), (18, 21, 80, 12), (19, 20, 25, 3), (19, 22, 70, 11),
(20, 21, 35, 4), (20, 23, 50, 7), (21, 24, 75, 10), (22, 23, 15, 1), (22, 25, 60, 8),
(23, 24, 45, 6), (23, 26, 55, 7), (24, 27, 90, 14), (25, 26, 30, 3), (25, 28, 65, 9),
(26, 27, 40, 5), (26, 29, 70, 11), (27, 29, 50, 6), (28, 29, 25, 2), (0, 4, 110, 18),
(1, 5, 85, 11), (2, 6, 95, 14), (3, 9, 120, 22), (4, 8, 70, 9), (5, 9, 60, 8),
(6, 12, 110, 16), (7, 11, 65, 9), (8, 12, 80, 11), (9, 15, 130, 24), (10, 14, 55, 7),
(11, 15, 70, 9), (12, 18, 115, 19), (13, 17, 60, 8), (14, 18, 75, 10), (15, 21, 140, 25),
(16, 20, 65, 9), (17, 21, 85, 12), (18, 24, 125, 20), (19, 23, 60, 8), (20, 24, 80, 11),
(21, 27, 135, 23), (22, 26, 55, 7), (23, 27, 75, 10), (24, 29, 110, 17), (0, 7, 200, 35),
(3, 12, 180, 28), (10, 19, 150, 22), (13, 22, 140, 21), (16, 25, 160, 26), (1, 8, 95, 13),
(2, 9, 105, 15), (7, 13, 85, 12), (11, 17, 90, 13), (19, 25, 80, 12), (20, 26, 85, 13)
]


# UNION FIND

pai = []
rank = []

for i in range(NUM_CIDADES):
    pai.append(i)
    rank.append(0)

def find(x):
    if pai[x] != x:
        pai[x] = find(pai[x])
    return pai[x]

def union(x, y):
    raiz_x = find(x)
    raiz_y = find(y)

    if raiz_x == raiz_y:
        return False

    if rank[raiz_x] < rank[raiz_y]:
        pai[raiz_x] = raiz_y
    elif rank[raiz_x] > rank[raiz_y]:
        pai[raiz_y] = raiz_x
    else:
        pai[raiz_y] = raiz_x
        rank[raiz_x] += 1

    return True


# KRUSKAL

arestas_ordenadas = sorted(CONEXOES, key=lambda x: x[2])

mst = []
custo_total = 0

for origem, destino, custo, latencia in arestas_ordenadas:

    if union(origem, destino):
        mst.append((origem, destino, custo))
        custo_total += custo

        if len(mst) == NUM_CIDADES - 1:
            break

print("=" * 50)
print("ÁRVORE GERADORA MÍNIMA (KRUSKAL)")
print("=" * 50)

for origem, destino, custo in mst:
    print(f"{origem} - {destino} | Custo = {custo}")

print("\nCusto Total:", custo_total)


# GRAFO PARA DIJKSTRA

grafo = []

for i in range(NUM_CIDADES):
    grafo.append([])

for origem, destino, custo, latencia in CONEXOES:
    grafo[origem].append((destino, latencia))
    grafo[destino].append((origem, latencia))


# DIJKSTRA MANUAL

INF = 999999

distancias = [INF] * NUM_CIDADES
visitado = [False] * NUM_CIDADES

distancias[0] = 0

for _ in range(NUM_CIDADES):

    menor = INF
    atual = -1

    for i in range(NUM_CIDADES):
        if not visitado[i] and distancias[i] < menor:
            menor = distancias[i]
            atual = i

    if atual == -1:
        break

    visitado[atual] = True

    for vizinho, peso in grafo[atual]:

        nova_distancia = distancias[atual] + peso

        if nova_distancia < distancias[vizinho]:
            distancias[vizinho] = nova_distancia


# RESULTADO DIJKSTRA
print("\n")
print("=" * 50)
print("LATÊNCIAS A PARTIR DA CIDADE 0")
print("=" * 50)

for cidade in range(NUM_CIDADES):
    print(
        f"Cidade 0 - Cidade {cidade}: "
        f"{distancias[cidade]} ms"
    )
