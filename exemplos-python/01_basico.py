# Entrada, conversão, processamento e saída
nome = input("Nome: ")
nota1 = float(input("Primeira nota: "))
nota2 = float(input("Segunda nota: "))

media = (nota1 + nota2) / 2

print(f"Aluno: {nome}")
print(f"Média: {media:.2f}")
