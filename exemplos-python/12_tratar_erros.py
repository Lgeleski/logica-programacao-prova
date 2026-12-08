# Programa: tratar entrada inválida
try:
    idade = int(input("Digite sua idade: "))
    print("Idade informada:", idade)
except ValueError:
    print("Erro: digite um número inteiro.")
