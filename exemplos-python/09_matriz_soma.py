# Programa: somar todos os valores de uma matriz 3x3
matriz = []
for linha in range(3):
    nova_linha = []
    for coluna in range(3):
        valor = int(input(f"Valor [{linha}][{coluna}]: "))
        nova_linha.append(valor)
    matriz.append(nova_linha)

soma = 0
for linha in matriz:
    for valor in linha:
        soma += valor
print("Matriz:")
for linha in matriz:
    print(linha)
print("Soma total:", soma)
