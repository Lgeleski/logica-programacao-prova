import csv

with open("alunos.csv", "r", newline="", encoding="utf-8") as arquivo:
    leitor = csv.DictReader(arquivo)

    for aluno in leitor:
        nome = aluno["nome"]
        nota = float(aluno["nota"])
        print(f"{nome}: {nota:.1f}")
