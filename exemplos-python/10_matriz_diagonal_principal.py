# Programa: somar a diagonal principal de uma matriz 3x3
matriz = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
soma = 0
for i in range(3):
    soma += matriz[i][i]
print("Soma da diagonal principal:", soma)
