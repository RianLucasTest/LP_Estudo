import random


def orienteering(grafo, recompensas, inicio, orcamento):
    # dp: armazena os estados alcançáveis para cada gasto.
    # tabela: armazena o maior lucro por vértice e gasto.
    # anterior: armazena os predecessores dos estados.
    V = len(grafo)
    dp = [{} for _ in range(orcamento + 1)]
    tabela = [[-1] * (orcamento + 1) for _ in range(V)]
    anterior = {}

    # Caso base: inicia no vértice de partida, com custo zero
    # e lucro igual à recompensa do vértice inicial.
    visitados = (inicio,)
    dp[0][(inicio, visitados)] = recompensas[inicio]
    melhorEstado = (0, inicio, visitados)
    lucroMaximo = recompensas[inicio]
    anterior[melhorEstado] = None

    # Percorre os gastos em ordem crescente e analisa
    # todos os estados armazenados para cada gasto.
    for custo in range(orcamento + 1):
        fila = list(dp[custo])

        for atual, visitados in fila:
            lucro = dp[custo][(atual, visitados)]
            tabela[atual][custo] = max(tabela[atual][custo], lucro)

            if lucro > lucroMaximo:
                lucroMaximo = lucro
                melhorEstado = (custo, atual, visitados)

            # Analisa os possíveis deslocamentos e descarta
            # aqueles que ultrapassam o orçamento disponível.
            for vizinho, peso in grafo[atual]:
                novoCusto = custo + peso
                if novoCusto > orcamento:
                    continue

                # Atualiza o lucro e os visitados, coletando a recompensa apenas na primeira 
                # visita. A ordenação permite identificar estados equivalentes.
                novosVisitados = visitados
                novoLucro = lucro

                if vizinho not in visitados:
                    novosVisitados = tuple(sorted(visitados + (vizinho,)))
                    novoLucro += recompensas[vizinho]
                novoEstado = (vizinho, novosVisitados)

                # Armazena apenas estados ainda não alcançados,
                # evitando a repetição de subproblemas.
                # Registra o predecessor para recuperar o trajeto.
                # Arestas de custo zero geram estados na fila atual.
                if novoEstado not in dp[novoCusto]:
                    dp[novoCusto][novoEstado] = novoLucro
                    anterior[(novoCusto, vizinho, novosVisitados)] = (custo, atual, visitados)
                    if peso == 0:
                        fila.append(novoEstado)

    # Recupera o trajeto de lucro máximo percorrendo
    # os predecessores do estado final até o inicial.
    trajeto = []
    estado = melhorEstado

    while estado is not None:
        trajeto.append(estado[1])
        estado = anterior[estado]

    return lucroMaximo, melhorEstado[0], trajeto[::-1], tabela


def main():

    V = int(input("Quantidade de vértices: "))
    while V <= 0:
        V = int(input("Valor inválido. Digite novamente: "))

    E = int(input("Quantidade de arestas: "))
    while not (0 <= E <= V * (V - 1) // 2):
        E = int(input("Quantidade inválida. Digite novamente: "))

    inicio = int(input("Vértice inicial: "))
    while not (0 <= inicio < V):
        inicio = int(input("Vértice inválido. Digite novamente: "))

    orcamento = int(input("Orçamento máximo: "))
    while orcamento < 0:
        orcamento = int(input("Orçamento inválido. Digite novamente: "))

    maxRecompensa = int(input("Recompensa máxima: "))
    while maxRecompensa < 0:
        maxRecompensa = int(input("Recompensa inválida. Digite novamente: "))

    grafo = [[] for _ in range(V)]
    recompensas = [random.randint(0, maxRecompensa) for _ in range(V)]

    for i in range(E):

        u = int(input("Primeiro vértice: "))
        while not (0 <= u < V) or len(grafo[u]) == V - 1:
            u = int(input("Vértice inválido ou sem conexões disponíveis. Digite novamente: "))

        v = int(input("Segundo vértice: "))
        while not (0 <= v < V) or u == v or any(vizinho == v for vizinho, peso in grafo[u]):
            v = int(input("Vértice inválido ou aresta existente. Digite novamente: "))

        custo = random.randint(0, orcamento)
        grafo[u].append((v, custo))
        grafo[v].append((u, custo))

    lucro, custo, trajeto, tabela = orienteering(grafo, recompensas, inicio, orcamento)

    print("\n===== TABELA =====")
    print("V/G", *range(orcamento + 1), sep="\t")

    for v in range(V):
        print(v, *tabela[v], sep="\t")

    print("\n===== RESULTADO =====")
    print("Lucro máximo:", lucro)
    print("Custo total:", custo)
    print("Trajeto:", trajeto)


main()