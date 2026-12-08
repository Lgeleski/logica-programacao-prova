# Programa: ler dados de um arquivo CSV
import csv

with open("alunos.csv", newline="", encoding="utf-8") as arquivo:
    leitor = csv.reader(arquivo)
    for linha in leitor:
        print(linha)
