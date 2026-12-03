import random
import sys


# Gera um tabuleiro com k células preenchidas aleatoriamente.
def gerarTabuleiro(n, k):

    # Inicializa o tabuleiro vazio.
    tabuleiro = [[0 for j in range(n)] for i in range(n)]

    # Seleciona k posições aleatórias sem repetição.
    posicoes = random.sample(range(n * n), k)

    for posicao in posicoes:

        # Converte a posição em linha e coluna.
        i = posicao // n
        j = posicao % n

        # Verifica os valores possíveis para a célula
        valores = candidatos(tabuleiro, i, j, n)

        # Descarta o tabuleiro caso não existam candidatos.
        if not valores:
            return None

        # Insere um candidato aleatório.
        tabuleiro[i][j] = random.choice(list(valores))

    return tabuleiro


# Retorna os valores permitidos para uma célula.
def candidatos(tabuleiro, linha, coluna, n):

    # Cada bloco possui dimensão 3 x (n/3).
    largura = n // 3

    # Obtém os valores presentes na linha e na coluna.
    usados = set(tabuleiro[linha])
    for i in range(n):
        usados.add(tabuleiro[i][coluna])

    # Determina as coordenadas iniciais do bloco.
    inicioLinha = (linha // 3) * 3
    inicioColuna = (coluna // largura) * largura

    # Adiciona os valores presentes no bloco aos usados
    for i in range(inicioLinha, inicioLinha + 3):
        for j in range(inicioColuna, inicioColuna + largura):
            usados.add(tabuleiro[i][j])

    # Retorna os números que ainda podem ser utilizados.
    return set(range(1, n + 1)) - usados


# Resolve o Sudoku utilizando backtracking.
def resolver(tabuleiro, n):

    # Busca a primeira célula vazia.
    for i in range(n):
        for j in range(n):

            if tabuleiro[i][j] == 0:
                valores = candidatos(tabuleiro, i, j, n)

                # Testa os candidatos(valores possíveis na célula) 
                # em ordem crescente.
                for valor in sorted(valores):
                    tabuleiro[i][j] = valor

                    # Chamada recursiva para resolver células restantes
                    if resolver(tabuleiro, n):
                        return True

                    # Caso a célula (i, j) resulte num beco sem-saída
                    # a chamada "resolver()" retorna False e realiza o
                    # backtracking: desfaz a escolha que resultou num erro.
                    tabuleiro[i][j] = 0

                # Se Nenhum candidato permite chegar a uma solução.
                return False

    # Caso base: não existem mais células vazias.
    return True


# Exibe o tabuleiro, representando células vazias por pontos.
def mostrarTabuleiro(tabuleiro):
    for linha in tabuleiro:
        for valor in linha:
            if valor == 0:
                print(".", end=" ")
            else:
                print(valor, end=" ")
        print()


def main():

    n = int(input("Informe a dimensão n: "))
    while n < 3 or n % 3 != 0:
        print("Dimensão inválida.")
        n = int(input("Informe a dimensão n novamente: "))

    k = int(input("Informe a quantidade de células preenchidas: "))
    while k < 0 or k > n * n:
        print("Quantidade de células inválida.")
        k = int(input("Informe a quantidade novamente: "))

    sys.setrecursionlimit(max(1000, n * n + 100))

    # Repete a geração até obter um tabuleiro solucionável.
    while True:
        tabuleiro = gerarTabuleiro(n, k)

        if tabuleiro is not None:

            # Preserva o estado inicial do tabuleiro.
            inicial = [linha.copy() for linha in tabuleiro]

            # Encerra o laço somente se encontrar uma solução.
            if resolver(tabuleiro, n):
                break

    print("\nSudoku gerado:")
    mostrarTabuleiro(inicial)

    print("\nSolução encontrada:")
    mostrarTabuleiro(tabuleiro)


main()