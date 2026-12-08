matriz = [
    [2, 4, 6],
    [1, 3, 5],
    [7, 8, 9]
]

for linha in matriz:
    for elemento in linha:
        print(elemento, end=" ")
    print()

soma = sum(sum(linha) for linha in matriz)
print("Soma total:", soma)
