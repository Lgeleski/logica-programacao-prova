"""Projeto integrado de estudo: cadastro e análise de estudantes.

Combina funções, listas, dicionários, condicionais, laços, validação,
busca, ordenação, estatísticas, CSV, JSON e tratamento de exceções.
Execute com Python 3: python sistema_integrado.py
"""

import csv
import json
from pathlib import Path

ARQUIVO_DADOS = Path("estudantes.json")
ARQUIVO_RELATORIO = Path("relatorio_estudantes.csv")
MEDIA_APROVACAO = 7.0


def ler_texto(mensagem):
    while True:
        valor = input(mensagem).strip()
        if valor:
            return valor
        print("O campo não pode ficar vazio.")


def ler_nota(mensagem):
    while True:
        try:
            nota = float(input(mensagem).replace(",", "."))
            if 0 <= nota <= 10:
                return nota
            print("Informe uma nota entre 0 e 10.")
        except ValueError:
            print("Digite um número válido.")


def calcular_media(notas):
    return sum(notas) / len(notas) if notas else 0.0


def situacao(media):
    if media >= MEDIA_APROVACAO:
        return "Aprovado"
    if media >= 5:
        return "Recuperação"
    return "Reprovado"


def localizar_estudante(estudantes, matricula):
    for estudante in estudantes:
        if estudante["matricula"] == matricula:
            return estudante
    return None


def cadastrar_estudante(estudantes):
    matricula = ler_texto("Matrícula: ")
    if localizar_estudante(estudantes, matricula):
        print("Já existe um estudante com essa matrícula.")
        return

    nome = ler_texto("Nome: ")
    notas = [
        ler_nota("Primeira nota: "),
        ler_nota("Segunda nota: "),
        ler_nota("Terceira nota: ")
    ]

    estudantes.append({
        "matricula": matricula,
        "nome": nome,
        "notas": notas
    })
    print("Cadastro realizado.")


def exibir_estudante(estudante):
    media = calcular_media(estudante["notas"])
    print("-" * 48)
    print("Matrícula:", estudante["matricula"])
    print("Nome:", estudante["nome"])
    print("Notas:", ", ".join(f"{n:.1f}" for n in estudante["notas"]))
    print(f"Média: {media:.2f}")
    print("Situação:", situacao(media))


def listar_estudantes(estudantes):
    if not estudantes:
        print("Nenhum cadastro encontrado.")
        return

    for estudante in sorted(estudantes, key=lambda item: item["nome"].casefold()):
        exibir_estudante(estudante)


def buscar_estudante(estudantes):
    matricula = ler_texto("Matrícula para buscar: ")
    estudante = localizar_estudante(estudantes, matricula)
    if estudante:
        exibir_estudante(estudante)
    else:
        print("Estudante não encontrado.")


def atualizar_notas(estudantes):
    matricula = ler_texto("Matrícula: ")
    estudante = localizar_estudante(estudantes, matricula)
    if not estudante:
        print("Estudante não encontrado.")
        return

    print("Informe as três novas notas.")
    estudante["notas"] = [
        ler_nota("Primeira nota: "),
        ler_nota("Segunda nota: "),
        ler_nota("Terceira nota: ")
    ]
    print("Notas atualizadas.")


def remover_estudante(estudantes):
    matricula = ler_texto("Matrícula para remover: ")
    estudante = localizar_estudante(estudantes, matricula)
    if estudante is None:
        print("Estudante não encontrado.")
        return

    estudantes.remove(estudante)
    print("Cadastro removido.")


def mostrar_estatisticas(estudantes):
    if not estudantes:
        print("Não há dados para calcular.")
        return

    medias = [calcular_media(e["notas"]) for e in estudantes]
    aprovados = sum(media >= MEDIA_APROVACAO for media in medias)
    recuperacao = sum(5 <= media < MEDIA_APROVACAO for media in medias)
    reprovados = sum(media < 5 for media in medias)

    melhor_indice = medias.index(max(medias))
    pior_indice = medias.index(min(medias))

    print(f"Total de estudantes: {len(estudantes)}")
    print(f"Média geral: {sum(medias) / len(medias):.2f}")
    print(f"Aprovados: {aprovados}")
    print(f"Em recuperação: {recuperacao}")
    print(f"Reprovados: {reprovados}")
    print("Maior média:", estudantes[melhor_indice]["nome"], f"({medias[melhor_indice]:.2f})")
    print("Menor média:", estudantes[pior_indice]["nome"], f"({medias[pior_indice]:.2f})")


def salvar_dados(estudantes):
    with ARQUIVO_DADOS.open("w", encoding="utf-8") as arquivo:
        json.dump(estudantes, arquivo, ensure_ascii=False, indent=4)
    print("Dados salvos em", ARQUIVO_DADOS)


def carregar_dados():
    if not ARQUIVO_DADOS.exists():
        return []

    try:
        with ARQUIVO_DADOS.open("r", encoding="utf-8") as arquivo:
            dados = json.load(arquivo)

        if not isinstance(dados, list):
            raise ValueError("O arquivo precisa conter uma lista.")

        # Validação estrutural básica antes de usar os registros.
        validos = []
        for item in dados:
            if (
                isinstance(item, dict)
                and {"matricula", "nome", "notas"} <= item.keys()
                and isinstance(item["notas"], list)
                and len(item["notas"]) == 3
            ):
                validos.append(item)
        return validos

    except (json.JSONDecodeError, OSError, ValueError) as erro:
        print("Não foi possível carregar os dados:", erro)
        return []


def exportar_csv(estudantes):
    campos = ["matricula", "nome", "nota1", "nota2", "nota3", "media", "situacao"]

    with ARQUIVO_RELATORIO.open("w", newline="", encoding="utf-8") as arquivo:
        escritor = csv.DictWriter(arquivo, fieldnames=campos)
        escritor.writeheader()

        for estudante in estudantes:
            media = calcular_media(estudante["notas"])
            escritor.writerow({
                "matricula": estudante["matricula"],
                "nome": estudante["nome"],
                "nota1": estudante["notas"][0],
                "nota2": estudante["notas"][1],
                "nota3": estudante["notas"][2],
                "media": round(media, 2),
                "situacao": situacao(media)
            })

    print("Relatório exportado para", ARQUIVO_RELATORIO)


def exibir_menu():
    print("\n===== SISTEMA ESCOLAR =====")
    print("1 - Cadastrar estudante")
    print("2 - Listar estudantes")
    print("3 - Buscar estudante")
    print("4 - Atualizar notas")
    print("5 - Remover estudante")
    print("6 - Mostrar estatísticas")
    print("7 - Exportar relatório CSV")
    print("8 - Salvar dados")
    print("0 - Salvar e sair")


def main():
    estudantes = carregar_dados()

    while True:
        exibir_menu()
        opcao = input("Escolha: ").strip()

        if opcao == "1":
            cadastrar_estudante(estudantes)
        elif opcao == "2":
            listar_estudantes(estudantes)
        elif opcao == "3":
            buscar_estudante(estudantes)
        elif opcao == "4":
            atualizar_notas(estudantes)
        elif opcao == "5":
            remover_estudante(estudantes)
        elif opcao == "6":
            mostrar_estatisticas(estudantes)
        elif opcao == "7":
            exportar_csv(estudantes)
        elif opcao == "8":
            salvar_dados(estudantes)
        elif opcao == "0":
            salvar_dados(estudantes)
            print("Programa encerrado.")
            break
        else:
            print("Opção inválida. Escolha uma opção do menu.")


if __name__ == "__main__":
    main()
