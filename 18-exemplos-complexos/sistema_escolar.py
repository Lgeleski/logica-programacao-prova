# Sistema escolar completo: cadastro, busca, alteração e estatísticas.

alunos = []

def ler_nota(mensagem):
    while True:
        try:
            nota = float(input(mensagem))
            if 0 <= nota <= 10:
                return nota
            print("A nota deve estar entre 0 e 10.")
        except ValueError:
            print("Digite um número válido.")

def calcular_situacao(media):
    if media >= 7:
        return "Aprovado"
    elif media >= 5:
        return "Recuperação"
    return "Reprovado"

def cadastrar():
    nome = input("Nome: ").strip()
    matricula = input("Matrícula: ").strip()

    if not nome or not matricula:
        print("Nome e matrícula são obrigatórios.")
        return

    if any(a["matricula"] == matricula for a in alunos):
        print("Matrícula já cadastrada.")
        return

    notas = [ler_nota("Nota 1: "), ler_nota("Nota 2: "), ler_nota("Nota 3: ")]
    media = sum(notas) / len(notas)

    alunos.append({
        "nome": nome,
        "matricula": matricula,
        "notas": notas,
        "media": media,
        "situacao": calcular_situacao(media)
    })
    print("Cadastro concluído.")

def listar():
    if not alunos:
        print("Não há alunos cadastrados.")
        return

    for aluno in sorted(alunos, key=lambda a: a["nome"].casefold()):
        print(
            f"{aluno['matricula']} | {aluno['nome']} | "
            f"Notas: {aluno['notas']} | Média: {aluno['media']:.2f} | "
            f"{aluno['situacao']}"
        )

def buscar():
    matricula = input("Matrícula: ").strip()
    for aluno in alunos:
        if aluno["matricula"] == matricula:
            print(aluno)
            return
    print("Aluno não encontrado.")

def atualizar():
    matricula = input("Matrícula: ").strip()
    for aluno in alunos:
        if aluno["matricula"] == matricula:
            notas = [ler_nota("Nova nota 1: "), ler_nota("Nova nota 2: "), ler_nota("Nova nota 3: ")]
            aluno["notas"] = notas
            aluno["media"] = sum(notas) / 3
            aluno["situacao"] = calcular_situacao(aluno["media"])
            print("Notas atualizadas.")
            return
    print("Aluno não encontrado.")

def estatisticas():
    if not alunos:
        print("Cadastre alunos primeiro.")
        return

    medias = [a["media"] for a in alunos]
    print(f"Total: {len(alunos)}")
    print(f"Média geral: {sum(medias) / len(medias):.2f}")
    print(f"Maior média: {max(medias):.2f}")
    print(f"Menor média: {min(medias):.2f}")
    for situacao in ("Aprovado", "Recuperação", "Reprovado"):
        quantidade = sum(a["situacao"] == situacao for a in alunos)
        print(f"{situacao}: {quantidade}")

while True:
    print("\\n1-Cadastrar  2-Listar  3-Buscar  4-Atualizar  5-Estatísticas  0-Sair")
    opcao = input("Opção: ").strip()

    if opcao == "1":
        cadastrar()
    elif opcao == "2":
        listar()
    elif opcao == "3":
        buscar()
    elif opcao == "4":
        atualizar()
    elif opcao == "5":
        estatisticas()
    elif opcao == "0":
        print("Programa encerrado.")
        break
    else:
        print("Opção inválida.")
