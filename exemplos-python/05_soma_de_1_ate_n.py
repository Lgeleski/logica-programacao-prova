# Programa: somar os números de 1 até N
n = int(input("Digite o valor de N: "))
soma = 0
for numero in range(1, n + 1):
    soma += numero
print("Soma:", soma)
