# Programa: mostrar a tabuada de um número
numero = int(input("Digite um número: "))
for multiplicador in range(1, 11):
    resultado = numero * multiplicador
    print(f"{numero} x {multiplicador} = {resultado}")
