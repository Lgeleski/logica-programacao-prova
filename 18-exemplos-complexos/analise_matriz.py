# Leitura e análise de uma matriz quadrada.

def ler_ordem():
    while True:
        try:
            n = int(input("Ordem da matriz: "))
            if n > 0:
                return n
            print("Digite uma ordem positiva.")
        except ValueError:
            print("Digite um inteiro.")

def ler_matriz(n):
    matriz = []
    for i in range(n):
        linha = []
        for j in range(n):
            while True:
                try:
                    linha.append(int(input(f"Elemento [{i}][{j}]: ")))
                    break
                except ValueError:
                    print("Digite um inteiro.")
        matriz.append(linha)
    return matriz

def exibir(matriz):
    for linha in matriz:
        print(" ".join(f"{valor:5}" for valor in linha))

def analisar(matriz):
    n = len(matriz)
    soma_principal = sum(matriz[i][i] for i in range(n))
    soma_secundaria = sum(matriz[i][n - 1 - i] for i in range(n))
    somas_linhas = [sum(linha) for linha in matriz]
    somas_colunas = [
        sum(matriz[i][j] for i in range(n))
        for j in range(n)
    ]
    transposta = [
        [matriz[i][j] for i in range(n)]
        for j in range(n)
    ]

    valores = [valor for linha in matriz for valor in linha]

    print("Soma total:", sum(valores))
    print("Somas das linhas:", somas_linhas)
    print("Somas das colunas:", somas_colunas)
    print("Diagonal principal:", soma_principal)
    print("Diagonal secundária:", soma_secundaria)
    print("Maior elemento:", max(valores))
    print("Menor elemento:", min(valores))
    print("Transposta:")
    exibir(transposta)

n = ler_ordem()
matriz = ler_matriz(n)
print("\\nMatriz original:")
exibir(matriz)
print("\\nAnálise:")
analisar(matriz)
