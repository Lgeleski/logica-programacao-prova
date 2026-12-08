# Exemplos grandes e complexos — Python

Esta seção reúne programas maiores, que combinam vários assuntos no mesmo código. A ideia é mostrar como construir sistemas completos, não apenas comandos isolados. Todos os exemplos estão resolvidos e comentados; não há atividades para responder.

## 1. Sistema completo de gerenciamento de alunos

Este programa combina:
- funções para separar responsabilidades;
- listas e dicionários para armazenar os alunos;
- condicionais para validar informações;
- laços de repetição para manter o menu funcionando;
- cálculos de média e situação;
- busca, alteração, exclusão e ordenação.

```python
alunos = []

def ler_nota(mensagem):
    while True:
        try:
            nota = float(input(mensagem))
            if 0 <= nota <= 10:
                return nota
            print("A nota precisa estar entre 0 e 10.")
        except ValueError:
            print("Digite um número válido.")

def cadastrar_aluno():
    nome = input("Nome: ").strip()
    if not nome:
        print("O nome não pode ficar vazio.")
        return

    matricula = input("Matrícula: ").strip()
    if any(aluno["matricula"] == matricula for aluno in alunos):
        print("Já existe um aluno com essa matrícula.")
        return

    notas = [
        ler_nota("Primeira nota: "),
        ler_nota("Segunda nota: "),
        ler_nota("Terceira nota: ")
    ]

    media = sum(notas) / len(notas)
    situacao = "Aprovado" if media >= 7 else "Recuperação" if media >= 5 else "Reprovado"

    alunos.append({
        "nome": nome,
        "matricula": matricula,
        "notas": notas,
        "media": media,
        "situacao": situacao
    })
    print("Aluno cadastrado.")

def listar_alunos():
    if not alunos:
        print("Nenhum aluno cadastrado.")
        return

    for aluno in sorted(alunos, key=lambda item: item["nome"].lower()):
        print("\\n------------------------------")
        print("Nome:", aluno["nome"])
        print("Matrícula:", aluno["matricula"])
        print("Notas:", aluno["notas"])
        print(f"Média: {aluno['media']:.2f}")
        print("Situação:", aluno["situacao"])

def buscar_aluno():
    matricula = input("Matrícula para buscar: ").strip()
    for aluno in alunos:
        if aluno["matricula"] == matricula:
            print(aluno)
            return
    print("Aluno não encontrado.")

def alterar_notas():
    matricula = input("Matrícula do aluno: ").strip()
    for aluno in alunos:
        if aluno["matricula"] == matricula:
            aluno["notas"] = [
                ler_nota("Nova primeira nota: "),
                ler_nota("Nova segunda nota: "),
                ler_nota("Nova terceira nota: ")
            ]
            aluno["media"] = sum(aluno["notas"]) / 3
            aluno["situacao"] = (
                "Aprovado" if aluno["media"] >= 7
                else "Recuperação" if aluno["media"] >= 5
                else "Reprovado"
            )
            print("Notas atualizadas.")
            return
    print("Aluno não encontrado.")

def excluir_aluno():
    matricula = input("Matrícula para excluir: ").strip()
    for indice, aluno in enumerate(alunos):
        if aluno["matricula"] == matricula:
            removido = alunos.pop(indice)
            print(f"{removido['nome']} foi removido.")
            return
    print("Aluno não encontrado.")

def mostrar_estatisticas():
    if not alunos:
        print("Cadastre alunos antes de consultar estatísticas.")
        return

    medias = [aluno["media"] for aluno in alunos]
    aprovados = sum(aluno["situacao"] == "Aprovado" for aluno in alunos)
    recuperacao = sum(aluno["situacao"] == "Recuperação" for aluno in alunos)
    reprovados = sum(aluno["situacao"] == "Reprovado" for aluno in alunos)

    print(f"Quantidade de alunos: {len(alunos)}")
    print(f"Média geral: {sum(medias) / len(medias):.2f}")
    print(f"Maior média: {max(medias):.2f}")
    print(f"Menor média: {min(medias):.2f}")
    print("Aprovados:", aprovados)
    print("Em recuperação:", recuperacao)
    print("Reprovados:", reprovados)

def menu():
    while True:
        print("\\n===== SISTEMA ESCOLAR =====")
        print("1 - Cadastrar aluno")
        print("2 - Listar alunos")
        print("3 - Buscar aluno")
        print("4 - Alterar notas")
        print("5 - Excluir aluno")
        print("6 - Estatísticas")
        print("0 - Sair")

        opcao = input("Escolha: ").strip()

        if opcao == "1":
            cadastrar_aluno()
        elif opcao == "2":
            listar_alunos()
        elif opcao == "3":
            buscar_aluno()
        elif opcao == "4":
            alterar_notas()
        elif opcao == "5":
            excluir_aluno()
        elif opcao == "6":
            mostrar_estatisticas()
        elif opcao == "0":
            print("Sistema encerrado.")
            break
        else:
            print("Opção inválida.")

menu()
```

**Como o programa funciona:** a lista `alunos` guarda um dicionário para cada pessoa. Cada dicionário reúne nome, matrícula, notas, média e situação. O menu chama uma função diferente conforme a opção escolhida. Assim, o código fica dividido em partes menores e mais fáceis de entender.

## 2. Sistema de estoque com movimentações

Este exemplo mistura dicionários, listas, funções, validação, cálculos e menu. O estoque é representado por um dicionário em que o código do produto identifica seus dados.

```python
estoque = {
    "P001": {"nome": "Teclado", "preco": 85.90, "quantidade": 10},
    "P002": {"nome": "Mouse", "preco": 49.90, "quantidade": 15},
    "P003": {"nome": "Monitor", "preco": 799.00, "quantidade": 5}
}
movimentacoes = []

def ler_inteiro(mensagem, minimo=0):
    while True:
        try:
            valor = int(input(mensagem))
            if valor >= minimo:
                return valor
            print(f"Digite um valor maior ou igual a {minimo}.")
        except ValueError:
            print("Digite um número inteiro.")

def listar_estoque():
    print("\\nCÓDIGO | PRODUTO | PREÇO | QUANTIDADE | TOTAL")
    for codigo, produto in estoque.items():
        total = produto["preco"] * produto["quantidade"]
        print(
            f"{codigo} | {produto['nome']} | "
            f"R$ {produto['preco']:.2f} | "
            f"{produto['quantidade']} | R$ {total:.2f}"
        )

def cadastrar_produto():
    codigo = input("Código: ").strip().upper()
    if codigo in estoque:
        print("Esse código já existe.")
        return

    nome = input("Nome: ").strip()
    if not nome:
        print("Nome inválido.")
        return

    while True:
        try:
            preco = float(input("Preço: R$ "))
            if preco > 0:
                break
            print("O preço precisa ser positivo.")
        except ValueError:
            print("Digite um preço válido.")

    quantidade = ler_inteiro("Quantidade inicial: ")
    estoque[codigo] = {
        "nome": nome,
        "preco": preco,
        "quantidade": quantidade
    }
    print("Produto cadastrado.")

def registrar_movimentacao(tipo):
    codigo = input("Código do produto: ").strip().upper()
    if codigo not in estoque:
        print("Produto não encontrado.")
        return

    quantidade = ler_inteiro("Quantidade: ", 1)
    produto = estoque[codigo]

    if tipo == "SAÍDA" and quantidade > produto["quantidade"]:
        print("Estoque insuficiente.")
        return

    if tipo == "ENTRADA":
        produto["quantidade"] += quantidade
    else:
        produto["quantidade"] -= quantidade

    movimentacoes.append({
        "codigo": codigo,
        "produto": produto["nome"],
        "tipo": tipo,
        "quantidade": quantidade
    })
    print("Movimentação registrada.")

def relatorio_estoque():
    if not estoque:
        print("Estoque vazio.")
        return

    valor_total = sum(
        produto["preco"] * produto["quantidade"]
        for produto in estoque.values()
    )
    menor_estoque = min(
        estoque.items(),
        key=lambda item: item[1]["quantidade"]
    )

    print(f"Produtos cadastrados: {len(estoque)}")
    print(f"Valor total em estoque: R$ {valor_total:.2f}")
    print(
        "Menor quantidade:",
        menor_estoque[1]["nome"],
        "-",
        menor_estoque[1]["quantidade"]
    )
    print("Produtos que precisam de reposição:")
    for produto in estoque.values():
        if produto["quantidade"] <= 3:
            print("-", produto["nome"])

def ver_movimentacoes():
    if not movimentacoes:
        print("Ainda não existem movimentações.")
        return

    for item in movimentacoes:
        print(
            item["tipo"], "-", item["produto"],
            "- Quantidade:", item["quantidade"]
        )

def executar():
    while True:
        print("\\n===== CONTROLE DE ESTOQUE =====")
        print("1 - Listar estoque")
        print("2 - Cadastrar produto")
        print("3 - Registrar entrada")
        print("4 - Registrar saída")
        print("5 - Relatório")
        print("6 - Histórico")
        print("0 - Sair")

        opcao = input("Opção: ").strip()

        if opcao == "1":
            listar_estoque()
        elif opcao == "2":
            cadastrar_produto()
        elif opcao == "3":
            registrar_movimentacao("ENTRADA")
        elif opcao == "4":
            registrar_movimentacao("SAÍDA")
        elif opcao == "5":
            relatorio_estoque()
        elif opcao == "6":
            ver_movimentacoes()
        elif opcao == "0":
            break
        else:
            print("Opção inválida.")

executar()
```

**Como o programa funciona:** cada produto possui preço e quantidade. Uma entrada aumenta a quantidade; uma saída diminui. Antes de registrar uma saída, o programa verifica se existe quantidade suficiente. O histórico é armazenado em uma lista separada.

## 3. Análise completa de uma matriz

O exemplo recebe uma matriz quadrada e calcula soma total, soma das linhas e colunas, diagonal principal, diagonal secundária, maior e menor valor e a matriz transposta.

```python
def ler_matriz(tamanho):
    matriz = []
    for linha in range(tamanho):
        linha_atual = []
        for coluna in range(tamanho):
            while True:
                try:
                    valor = int(input(
                        f"Valor [{linha}][{coluna}]: "
                    ))
                    linha_atual.append(valor)
                    break
                except ValueError:
                    print("Digite um número inteiro.")
        matriz.append(linha_atual)
    return matriz

def mostrar_matriz(matriz):
    for linha in matriz:
        print(" ".join(f"{valor:5}" for valor in linha))

def analisar_matriz(matriz):
    n = len(matriz)
    soma_total = 0
    soma_diagonal = 0
    soma_secundaria = 0
    somas_linhas = []
    somas_colunas = []

    for i in range(n):
        soma_linha = sum(matriz[i])
        soma_coluna = sum(matriz[j][i] for j in range(n))
        somas_linhas.append(soma_linha)
        somas_colunas.append(soma_coluna)
        soma_total += soma_linha
        soma_diagonal += matriz[i][i]
        soma_secundaria += matriz[i][n - 1 - i]

    transposta = []
    for coluna in range(n):
        nova_linha = []
        for linha in range(n):
            nova_linha.append(matriz[linha][coluna])
        transposta.append(nova_linha)

    print("\\nSoma total:", soma_total)
    print("Somas das linhas:", somas_linhas)
    print("Somas das colunas:", somas_colunas)
    print("Diagonal principal:", soma_diagonal)
    print("Diagonal secundária:", soma_secundaria)
    print("Maior valor:", max(max(linha) for linha in matriz))
    print("Menor valor:", min(min(linha) for linha in matriz))
    print("Matriz transposta:")
    mostrar_matriz(transposta)

    if soma_diagonal == soma_secundaria:
        print("As diagonais possuem a mesma soma.")
    else:
        print("As diagonais possuem somas diferentes.")

while True:
    try:
        tamanho = int(input("Ordem da matriz quadrada: "))
        if tamanho > 0:
            break
        print("A ordem precisa ser positiva.")
    except ValueError:
        print("Digite um número inteiro.")

matriz = ler_matriz(tamanho)
print("\\nMatriz original:")
mostrar_matriz(matriz)
analisar_matriz(matriz)
```

**Como o programa funciona:** são usados dois laços para percorrer as posições da matriz. A posição `matriz[i][i]` representa a diagonal principal; já `matriz[i][n - 1 - i]` percorre a diagonal secundária. A transposta troca linhas por colunas.

## 4. Ordenação e busca em uma lista de registros

Aqui os dados são organizados por nota, nome e matrícula. O programa demonstra ordenação com `sorted`, busca linear e cálculo de estatísticas.

```python
registros = [
    {"nome": "Ana", "matricula": 104, "nota": 8.5},
    {"nome": "Bruno", "matricula": 102, "nota": 6.8},
    {"nome": "Carla", "matricula": 105, "nota": 9.2},
    {"nome": "Daniel", "matricula": 101, "nota": 7.4},
    {"nome": "Eduarda", "matricula": 103, "nota": 5.9}
]

def exibir(lista):
    for pessoa in lista:
        print(
            f"{pessoa['matricula']} - {pessoa['nome']} "
            f"- Nota: {pessoa['nota']:.1f}"
        )

def buscar_por_matricula(matricula):
    for pessoa in registros:
        if pessoa["matricula"] == matricula:
            return pessoa
    return None

def relatorio():
    notas = [pessoa["nota"] for pessoa in registros]
    media = sum(notas) / len(notas)

    acima_media = [
        pessoa for pessoa in registros
        if pessoa["nota"] >= media
    ]

    print(f"Média da turma: {media:.2f}")
    print("Maior nota:", max(notas))
    print("Menor nota:", min(notas))
    print("Acima ou igual à média:")
    exibir(acima_media)

print("ORDEM ALFABÉTICA")
exibir(sorted(registros, key=lambda pessoa: pessoa["nome"]))

print("\\nORDEM DE NOTA — MAIOR PARA MENOR")
exibir(sorted(registros, key=lambda pessoa: pessoa["nota"], reverse=True))

print("\\nBUSCA")
resultado = buscar_por_matricula(102)
if resultado is not None:
    print("Encontrado:", resultado)
else:
    print("Matrícula não encontrada.")

print("\\nRELATÓRIO")
relatorio()
```

**Como o programa funciona:** cada registro é um dicionário. A função `sorted` cria uma nova lista ordenada, sem modificar a original. O parâmetro `key` indica qual informação será usada na ordenação.

## 5. Leitura de CSV, análise e geração de relatório

O programa lê alunos de um arquivo CSV, calcula médias e situações e grava um novo relatório. O arquivo de entrada deve ter as colunas `nome,nota1,nota2,nota3`.

```python
import csv

arquivo_entrada = "alunos.csv"
arquivo_saida = "relatorio_alunos.csv"

def calcular_situacao(media):
    if media >= 7:
        return "Aprovado"
    elif media >= 5:
        return "Recuperação"
    return "Reprovado"

def processar_arquivo():
    resultados = []

    try:
        with open(arquivo_entrada, "r", encoding="utf-8", newline="") as arquivo:
            leitor = csv.DictReader(arquivo)

            for linha in leitor:
                try:
                    notas = [
                        float(linha["nota1"]),
                        float(linha["nota2"]),
                        float(linha["nota3"])
                    ]

                    if any(nota < 0 or nota > 10 for nota in notas):
                        print("Nota fora do intervalo:", linha["nome"])
                        continue

                    media = sum(notas) / 3
                    resultados.append({
                        "nome": linha["nome"],
                        "media": round(media, 2),
                        "situacao": calcular_situacao(media)
                    })
                except (ValueError, KeyError):
                    print("Registro inválido ignorado:", linha)

    except FileNotFoundError:
        print("O arquivo de entrada não foi encontrado.")
        return

    if not resultados:
        print("Nenhum registro válido foi encontrado.")
        return

    with open(arquivo_saida, "w", encoding="utf-8", newline="") as arquivo:
        campos = ["nome", "media", "situacao"]
        escritor = csv.DictWriter(arquivo, fieldnames=campos)
        escritor.writeheader()
        escritor.writerows(resultados)

    media_geral = sum(item["media"] for item in resultados) / len(resultados)
    print("Registros processados:", len(resultados))
    print(f"Média geral: {media_geral:.2f}")
    print("Relatório salvo em:", arquivo_saida)

processar_arquivo()
```

**Como o programa funciona:** `DictReader` transforma cada linha em um dicionário. O bloco `try/except` trata dados inválidos e arquivo inexistente. `DictWriter` cria outro CSV com os resultados calculados.

## Conceitos que aparecem nos exemplos

| Conceito | Onde aparece |
|---|---|
| Variáveis e operadores | Todos os programas |
| if, elif e else | Validação e situação dos alunos |
| for e while | Menus, leitura e percursos |
| Funções e return | Todos os sistemas |
| Listas e dicionários | Alunos, estoque e registros |
| Matrizes e índices | Análise de matriz |
| Ordenação e busca | Registros de alunos |
| try e except | Entrada de dados e CSV |
| Arquivos CSV | Relatório de notas |
| List comprehensions | Filtros e cálculos |

Esses exemplos são maiores porque juntam vários conteúdos em um único programa, como acontece em trabalhos e avaliações que exigem mais do que escrever um comando isolado.
