# Aprofundamento avançado de Python e lógica de programação

Este módulo aprofunda os assuntos do guia. Os códigos são exemplos resolvidos e comentados: não há listas de exercícios para o estudante completar. A ideia é entender como combinar estruturas simples para construir programas maiores.

## 1. Como pensar em um programa complexo

Antes de escrever código, transforme o problema em partes menores:

1. **Entrada:** quais dados chegam ao programa?
2. **Validação:** quais dados são aceitos?
3. **Processamento:** quais cálculos e regras precisam ser aplicados?
4. **Armazenamento:** quais informações precisam continuar disponíveis?
5. **Saída:** o que será mostrado ou salvo?
6. **Erros:** o que acontece quando o usuário informa algo inválido?

Exemplo: um sistema de notas recebe nome e avaliações, valida as notas, calcula média, classifica a situação e gera um relatório. Cada etapa pode virar uma função.

## 2. Escopo, parâmetros, retorno e funções

- **Parâmetro:** variável que recebe um dado na chamada da função.
- **Argumento:** valor enviado na chamada.
- **return:** devolve um resultado ao trecho que chamou a função.
- **Variável local:** existe dentro da função.
- **Variável global:** existe fora das funções; deve ser usada com cuidado.
- Uma função deve ter uma responsabilidade clara.

```python
def calcular_media(notas):
    if not notas:
        raise ValueError("A lista de notas está vazia.")

    if any(nota < 0 or nota > 10 for nota in notas):
        raise ValueError("As notas devem estar entre 0 e 10.")

    return sum(notas) / len(notas)


def classificar(media):
    if media >= 7:
        return "Aprovado"
    elif media >= 5:
        return "Recuperação"
    return "Reprovado"


notas_aluno = [8.5, 7.0, 9.0]
media = calcular_media(notas_aluno)
print(f"Média: {media:.2f}")
print("Situação:", classificar(media))
```

O cálculo fica separado da classificação. Assim, cada função pode ser reutilizada em diferentes partes do sistema.

## 3. Validação de dados e lógica booleana

Operadores:
- `and`: todas as condições precisam ser verdadeiras.
- `or`: pelo menos uma condição precisa ser verdadeira.
- `not`: inverte o valor lógico.
- `in`: verifica se um elemento pertence a uma coleção.
- `is`: verifica identidade de objetos; não substitui `==` para comparar valores.

```python
idade = 17
tem_autorizacao = True
documento_valido = True

pode_participar = (
    idade >= 16
    and tem_autorizacao
    and documento_valido
)

if pode_participar:
    print("Cadastro permitido.")
else:
    print("Cadastro não permitido.")
```

Atenção à precedência: parênteses deixam a intenção explícita. Em validações importantes, prefira condições separadas e nomes claros.

## 4. Laços avançados: acumuladores, contadores e sentinelas

- **Contador:** registra quantas vezes algo aconteceu.
- **Acumulador:** soma ou combina valores ao longo do laço.
- **Sentinela:** valor especial que encerra a leitura.
- **break:** encerra o laço imediatamente.
- **continue:** pula para a próxima repetição.

```python
soma = 0
quantidade = 0
maior = None
menor = None

while True:
    entrada = input("Digite uma nota ou FIM: ").strip()

    if entrada.lower() == "fim":
        break

    try:
        nota = float(entrada.replace(",", "."))
    except ValueError:
        print("Digite um número válido.")
        continue

    if not 0 <= nota <= 10:
        print("A nota deve estar entre 0 e 10.")
        continue

    soma += nota
    quantidade += 1
    maior = nota if maior is None or nota > maior else maior
    menor = nota if menor is None or nota < menor else menor

if quantidade:
    print(f"Quantidade: {quantidade}")
    print(f"Média: {soma / quantidade:.2f}")
    print(f"Maior: {maior:.2f} | Menor: {menor:.2f}")
else:
    print("Nenhuma nota válida foi informada.")
```

## 5. Listas em profundidade

Listas são mutáveis, ordenadas e permitem repetição.

Operações fundamentais:
- `append(x)`: adiciona um elemento ao final.
- `extend(itens)`: adiciona vários elementos.
- `insert(i, x)`: insere em uma posição.
- `remove(x)`: remove a primeira ocorrência do valor.
- `pop(i)`: remove e devolve um elemento.
- `sort()`: ordena a própria lista.
- `sorted(lista)`: cria uma nova lista ordenada.
- `reverse()`: inverte a própria lista.
- `len(lista)`, `sum(lista)`, `min(lista)`, `max(lista)`.

Índices começam em zero. Índices negativos contam a partir do fim. Fatiamento usa `lista[inicio:fim:passo]`, sem incluir o índice final.

```python
valores = [12, 5, 18, 5, 9, 21]
print(valores[0])       # primeiro
print(valores[-1])      # último
print(valores[1:4])     # posições 1, 2 e 3
print(valores[::2])     # de dois em dois

sem_repeticoes = list(dict.fromkeys(valores))
ordenados = sorted(sem_repeticoes)
print(ordenados)

# Filtragem e transformação
pares_dobrados = [n * 2 for n in valores if n % 2 == 0]
print(pares_dobrados)
```

**Cópia x referência:** `b = a` não cria outra lista; as duas variáveis apontam para a mesma lista. Use `b = a.copy()` para uma cópia superficial.

```python
original = [10, 20, 30]
referencia = original
copia = original.copy()

referencia.append(40)
copia.append(50)

print(original)  # [10, 20, 30, 40]
print(copia)     # [10, 20, 30, 50]
```

## 6. Tuplas, conjuntos e dicionários

### Tuplas
Tuplas são ordenadas e imutáveis. São úteis para registros que não devem ser alterados.

```python
coordenada = (15, 30)
x, y = coordenada
print(x, y)

# Uma tupla de um elemento precisa da vírgula
somente_um = (8,)
```

### Conjuntos (set)
Conjuntos não mantêm posições e não armazenam elementos repetidos.

```python
turma_a = {"Ana", "Bruno", "Caio"}
turma_b = {"Bruno", "Diana", "Eva"}

print(turma_a | turma_b)  # união
print(turma_a & turma_b)  # interseção
print(turma_a - turma_b)  # diferença
print(turma_a ^ turma_b)  # diferença simétrica
```

### Dicionários
Dicionários armazenam pares chave-valor. As chaves devem ser únicas.

```python
aluno = {
    "nome": "Marina",
    "notas": [8.0, 9.5, 7.5],
    "ativo": True
}

aluno["turma"] = "2A"
aluno["notas"].append(10)
media = sum(aluno["notas"]) / len(aluno["notas"])

for chave, valor in aluno.items():
    print(chave, "=>", valor)

print(f"Média: {media:.2f}")
```

Métodos importantes: `get(chave, padrão)`, `keys()`, `values()`, `items()`, `update()`, `pop()` e `setdefault()`.

## 7. Listas de dicionários: estrutura muito usada em sistemas

Cada dicionário representa um registro; a lista reúne todos os registros.

```python
produtos = [
    {"codigo": 101, "nome": "Teclado", "preco": 85.90, "estoque": 12},
    {"codigo": 102, "nome": "Mouse", "preco": 49.90, "estoque": 20},
    {"codigo": 103, "nome": "Monitor", "preco": 899.00, "estoque": 5},
]

# Busca
codigo_procurado = 102
produto = next(
    (p for p in produtos if p["codigo"] == codigo_procurado),
    None
)

if produto:
    print(produto["nome"], produto["preco"])

# Ordenação por preço
por_preco = sorted(produtos, key=lambda p: p["preco"])
for item in por_preco:
    print(item["nome"], item["preco"])

# Relatório de estoque baixo
estoque_baixo = [p for p in produtos if p["estoque"] < 10]
print(estoque_baixo)
```

A expressão `lambda p: p["preco"]` define o critério usado pela ordenação.

## 8. Matrizes e listas aninhadas

Uma matriz pode ser representada por uma lista de listas. A posição é acessada por linha e coluna: `matriz[linha][coluna]`.

```python
matriz = [
    [4, 7, 2],
    [1, 5, 9],
    [8, 3, 6]
]

linhas = len(matriz)
colunas = len(matriz[0])

for i in range(linhas):
    for j in range(colunas):
        print(f"matriz[{i}][{j}] = {matriz[i][j]}")

soma_total = sum(sum(linha) for linha in matriz)
diagonal_principal = sum(matriz[i][i] for i in range(3))
diagonal_secundaria = sum(matriz[i][2 - i] for i in range(3))
transposta = [
    [matriz[i][j] for i in range(linhas)]
    for j in range(colunas)
]

print("Total:", soma_total)
print("Diagonal principal:", diagonal_principal)
print("Diagonal secundária:", diagonal_secundaria)
print("Transposta:", transposta)
```

### Cuidado ao criar matrizes

Evite `matriz = [[0] * colunas] * linhas`, pois as linhas podem referenciar a mesma lista. Prefira:

```python
linhas, colunas = 3, 4
matriz = [[0 for _ in range(colunas)] for _ in range(linhas)]
```

### Multiplicação de matrizes

Se A possui dimensão m × n, B precisa possuir dimensão n × p. O resultado terá dimensão m × p.

```python
A = [[1, 2, 3], [4, 5, 6]]
B = [[7, 8], [9, 10], [11, 12]]

resultado = []
for i in range(len(A)):
    linha = []
    for j in range(len(B[0])):
        valor = 0
        for k in range(len(B)):
            valor += A[i][k] * B[k][j]
        linha.append(valor)
    resultado.append(linha)

print(resultado)  # [[58, 64], [139, 154]]
```

## 9. Pesquisa e ordenação

### Pesquisa linear
Verifica os elementos um por um. Funciona mesmo quando a lista não está ordenada. No pior caso, visita todos os n elementos: O(n).

```python
def busca_linear(lista, alvo):
    for indice, valor in enumerate(lista):
        if valor == alvo:
            return indice
    return -1

print(busca_linear([8, 3, 12, 5], 12))
```

### Pesquisa binária
Só funciona corretamente em uma sequência ordenada. A cada etapa, elimina aproximadamente metade das possibilidades: O(log n).

```python
def busca_binaria(lista_ordenada, alvo):
    inicio = 0
    fim = len(lista_ordenada) - 1

    while inicio <= fim:
        meio = (inicio + fim) // 2

        if lista_ordenada[meio] == alvo:
            return meio
        if lista_ordenada[meio] < alvo:
            inicio = meio + 1
        else:
            fim = meio - 1

    return -1

numeros = [2, 5, 8, 12, 16, 23, 38, 56]
print(busca_binaria(numeros, 23))
```

### Ordenação por seleção
Encontra o menor elemento da parte ainda não ordenada e o coloca na posição correta. É simples, mas custa O(n²).

```python
def selecao(lista):
    dados = lista.copy()

    for i in range(len(dados)):
        indice_menor = i
        for j in range(i + 1, len(dados)):
            if dados[j] < dados[indice_menor]:
                indice_menor = j
        dados[i], dados[indice_menor] = dados[indice_menor], dados[i]

    return dados

print(selecao([29, 10, 14, 37, 13]))
```

Na prática, prefira `sorted()` ou `.sort()`, que são eficientes e bem testados.

## 10. Recursividade

Uma função recursiva chama a si mesma. Ela precisa de:
1. **Caso-base:** condição que encerra as chamadas.
2. **Passo recursivo:** aproxima o problema do caso-base.

```python
def fatorial(n):
    if n < 0:
        raise ValueError("Não existe fatorial de número negativo.")
    if n <= 1:
        return 1
    return n * fatorial(n - 1)

print(fatorial(5))  # 120
```

A recursividade pode deixar alguns algoritmos mais claros, mas chamadas demais podem exceder o limite da pilha. Para contagens grandes, uma solução iterativa pode ser melhor.

## 11. Pilhas e filas

### Pilha (LIFO)
O último elemento inserido é o primeiro removido. Uma lista pode representar uma pilha com `append()` e `pop()`.

```python
pilha = []
pilha.append("página inicial")
pilha.append("sobre")
pilha.append("contato")

pagina_anterior = pilha.pop()
print("Voltando para:", pagina_anterior)
print("Pilha:", pilha)
```

### Fila (FIFO)
O primeiro elemento inserido é o primeiro removido. Use `collections.deque` para retirar elementos do início com eficiência.

```python
from collections import deque

fila = deque(["Ana", "Bruno", "Caio"])
fila.append("Diana")
atendido = fila.popleft()

print("Atendido:", atendido)
print("Aguardando:", list(fila))
```

## 12. Arquivos: texto, CSV e JSON

### Texto
`with open(...)` fecha o arquivo automaticamente, mesmo se ocorrer um erro.

```python
with open("registro.txt", "w", encoding="utf-8") as arquivo:
    arquivo.write("Sistema iniciado\n")

with open("registro.txt", "a", encoding="utf-8") as arquivo:
    arquivo.write("Novo registro\n")

with open("registro.txt", "r", encoding="utf-8") as arquivo:
    conteudo = arquivo.read()

print(conteudo)
```

Modos comuns: `r` leitura, `w` escrita sobrescrevendo, `a` acrescentar ao final. Use `encoding="utf-8"` para textos em português.

### CSV
```python
import csv

registros = [
    {"nome": "Ana", "nota": 8.5},
    {"nome": "Bruno", "nota": 7.0}
]

with open("notas.csv", "w", newline="", encoding="utf-8") as arquivo:
    campos = ["nome", "nota"]
    escritor = csv.DictWriter(arquivo, fieldnames=campos)
    escritor.writeheader()
    escritor.writerows(registros)

with open("notas.csv", "r", newline="", encoding="utf-8") as arquivo:
    leitor = csv.DictReader(arquivo)
    dados = list(leitor)

print(dados)
```

Os valores lidos do CSV normalmente chegam como texto. Converta para `int` ou `float` antes de fazer cálculos.

### JSON
JSON permite salvar estruturas como listas e dicionários.

```python
import json

configuracao = {
    "tema": "claro",
    "notificacoes": True,
    "atalhos": ["novo", "salvar", "sair"]
}

with open("config.json", "w", encoding="utf-8") as arquivo:
    json.dump(configuracao, arquivo, ensure_ascii=False, indent=4)

with open("config.json", "r", encoding="utf-8") as arquivo:
    configuracao_lida = json.load(arquivo)

print(configuracao_lida)
```

## 13. Tratamento de exceções

- `try`: trecho que pode gerar erro.
- `except`: trata um tipo específico de erro.
- `else`: executa se não ocorreu exceção.
- `finally`: executa ao final, com ou sem erro.
- `raise`: provoca uma exceção de forma intencional.

```python
def dividir(a, b):
    try:
        resultado = a / b
    except ZeroDivisionError:
        print("Não é possível dividir por zero.")
        return None
    except TypeError:
        print("Os valores precisam ser numéricos.")
        return None
    else:
        return resultado
    finally:
        print("Operação finalizada.")

print(dividir(10, 2))
print(dividir(10, 0))
```

Evite `except:` sem especificar o erro: isso pode esconder problemas que deveriam ser corrigidos.

## 14. Programação orientada a objetos (POO)

Uma classe define uma estrutura; um objeto é uma instância dessa classe. Atributos guardam dados e métodos representam comportamentos.

```python
class Conta:
    def __init__(self, titular, saldo_inicial=0):
        if saldo_inicial < 0:
            raise ValueError("Saldo inicial inválido.")
        self.titular = titular
        self._saldo = saldo_inicial

    def depositar(self, valor):
        if valor <= 0:
            raise ValueError("O depósito deve ser positivo.")
        self._saldo += valor

    def consultar_saldo(self):
        return self._saldo


conta = Conta("Marina", 100)
conta.depositar(50)
print(conta.consultar_saldo())
```

- `__init__`: inicializa o objeto.
- `self`: representa a própria instância.
- Encapsulamento: organiza o acesso aos dados e evita alterações indevidas.
- Herança: permite criar uma classe baseada em outra.
- Polimorfismo: objetos diferentes podem responder ao mesmo método de formas diferentes.

## 15. Complexidade de algoritmos

A notação Big O descreve como o custo cresce conforme aumenta a quantidade de dados.

| Complexidade | Ideia | Exemplo típico |
|---|---|---|
| O(1) | constante | acessar uma posição da lista |
| O(log n) | cresce lentamente | busca binária |
| O(n) | proporcional aos dados | busca linear |
| O(n log n) | comum em boas ordenações | merge sort |
| O(n²) | dois percursos aninhados | comparar todos os pares |

Dois laços aninhados que percorrem n elementos costumam produzir O(n²). Um laço dentro de outro nem sempre significa O(n²): depende de quantas vezes cada um executa.

## 16. Erros comuns que mudam o resultado

1. Usar `=` no lugar de `==`: atribuição não é comparação.
2. Esquecer que o limite final de `range(inicio, fim)` não é incluído.
3. Tentar acessar índice inexistente: pode gerar `IndexError`.
4. Converter texto inválido para número: pode gerar `ValueError`.
5. Dividir por zero: gera `ZeroDivisionError`.
6. Comparar texto numérico sem conversão: a ordenação pode ser alfabética.
7. Alterar uma lista enquanto percorre a mesma lista: pode pular elementos.
8. Confundir `append()` com `extend()`.
9. Esquecer o `return`: a função devolve `None`.
10. Criar matriz multiplicando uma lista: pode compartilhar referências entre linhas.

## 17. Projeto integrado: cadastro, notas, estatísticas e persistência

O arquivo `sistema_integrado.py`, nesta mesma pasta, combina funções, listas, dicionários, validação, ordenação, busca, estatísticas, CSV, JSON e tratamento de erros em um único programa executável.

Leia o projeto nesta ordem:
1. constantes e estrutura dos dados;
2. funções de validação;
3. operações de cadastro e busca;
4. cálculos e relatórios;
5. leitura e gravação de arquivos;
6. menu principal.

## 18. Como analisar qualquer código na prova

Ao ler um programa, acompanhe:
1. quais variáveis começam com quais valores;
2. qual condição é testada primeiro;
3. quantas vezes cada laço repete;
4. como cada variável muda em cada repetição;
5. quando uma função é chamada e o que retorna;
6. qual é a ordem dos elementos de listas, tuplas e matrizes;
7. qual saída é impressa ao final.

Uma técnica útil é montar uma tabela de rastreamento:

| Etapa | variável | valor antes | operação | valor depois |
|---|---|---:|---|---:|
| 1 | soma | 0 | soma + 4 | 4 |
| 2 | soma | 4 | soma + 7 | 11 |
| 3 | soma | 11 | soma + 2 | 13 |

Isso ajuda a descobrir a saída sem executar o programa.

## 19. Resumo de decisão: qual estrutura usar?

- Dados em sequência, com alteração e repetição: **lista**.
- Registro fixo e imutável: **tupla**.
- Elementos únicos e operações de conjunto: **set**.
- Dados identificados por nomes de campos: **dicionário**.
- Tabela de linhas e colunas: **lista de listas (matriz)**.
- Repetição com quantidade conhecida: geralmente **for**.
- Repetição até uma condição mudar: geralmente **while**.
- Código reutilizável com responsabilidade específica: **função**.
- Dados que precisam permanecer após fechar o programa: **arquivo**.
- Entidades com dados e comportamentos próprios: **classe/objeto**.
