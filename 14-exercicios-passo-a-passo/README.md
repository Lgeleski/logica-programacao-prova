# Exemplos passo a passo — consulta por assunto

Esta pasta reúne programas prontos e explicados. Cada exemplo mostra uma forma comum de resolver um tipo de problema. Não há lista de exercícios.

## 1. Par ou ímpar — decisão e operador módulo

```python
numero = int(input("Digite um número inteiro: "))

if numero % 2 == 0:
    print("O número é par.")
else:
    print("O número é ímpar.")
```

**Como funciona:** `input` recebe o valor, `int` converte para inteiro e `%` calcula o resto da divisão. Se o resto por 2 for zero, é par; caso contrário, é ímpar.

## 2. Média de três notas — cálculo e classificação

```python
nota1 = float(input("Primeira nota: "))
nota2 = float(input("Segunda nota: "))
nota3 = float(input("Terceira nota: "))

media = (nota1 + nota2 + nota3) / 3

if media >= 7:
    situacao = "Aprovado"
elif media >= 5:
    situacao = "Recuperação"
else:
    situacao = "Reprovado"

print(f"Média: {media:.2f}")
print("Situação:", situacao)
```

**Como funciona:** recebe três notas decimais, calcula a média e verifica as condições em ordem. `:.2f` apresenta duas casas decimais.

## 3. Maior de três valores — comparação

```python
a = float(input("Primeiro valor: "))
b = float(input("Segundo valor: "))
c = float(input("Terceiro valor: "))

maior = a
if b > maior:
    maior = b
if c > maior:
    maior = c

print("Maior valor:", maior)
```

**Como funciona:** considera inicialmente que A é o maior. Depois compara B e C com o maior valor encontrado até aquele momento.

## 4. Tabuada — repetição com for

```python
numero = int(input("Número da tabuada: "))

for multiplicador in range(1, 11):
    resultado = numero * multiplicador
    print(f"{numero} x {multiplicador} = {resultado}")
```

**Como funciona:** `range(1, 11)` gera de 1 até 10. A cada volta, o multiplicador muda e o cálculo é exibido.

## 5. Soma de 1 até N — acumulador

```python
n = int(input("Digite N: "))
soma = 0

for numero in range(1, n + 1):
    soma += numero

print("Soma:", soma)
```

**Como funciona:** a variável soma começa em zero. Cada número é adicionado a ela. O `n + 1` permite incluir o próprio N no intervalo.

## 6. Repetição com while — condição de parada

```python
contador = 1
while contador <= 5:
    print(contador)
    contador += 1
```

**Como funciona:** enquanto contador for menor ou igual a cinco, o bloco executa. O incremento evita que o laço fique repetindo para sempre.

## 7. Função com retorno

```python
def calcular dobro(numero):
    return numero * 2
```

O nome da função não pode conter espaços. Exemplo correto e completo:

```python
def calcular_dobro(numero):
    return numero * 2

valor = float(input("Valor: "))
resultado = calcular_dobro(valor)
print("Dobro:", resultado)
```

**Como funciona:** `def` cria a função, o parâmetro recebe o valor, `return` devolve o dobro e a chamada guarda o retorno em resultado.

## 8. Lista — armazenar vários valores

```python
nomes = []

for i in range(3):
    nome = input("Nome: ")
    nomes.append(nome)

print("Todos os nomes:", nomes)
print("Primeiro nome:", nomes[0])
print("Quantidade:", len(nomes))
```

**Como funciona:** a lista começa vazia; `append` adiciona itens ao final; índices começam em zero; `len` informa a quantidade.

## 9. Dicionário — dados com chave e valor

```python
aluno = {
    "nome": "Marina",
    "idade": 16,
    "nota": 8.5
}

print(aluno["nome"])
print(aluno["nota"])

aluno["nota"] = 9.0
print(aluno)
```

**Como funciona:** cada informação é acessada por uma chave. Atribuir um novo valor a uma chave atualiza o dado.

## 10. Matriz — linhas e colunas

```python
matriz = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

for linha in matriz:
    print(linha)

print("Elemento da primeira linha e segunda coluna:", matriz[0][1])
```

**Como funciona:** cada lista interna representa uma linha. Para acessar um elemento, use matriz[índice da linha][índice da coluna].

## 11. Soma de todos os valores de uma matriz

```python
matriz = [
    [1, 2],
    [3, 4]
]

soma = 0
for linha in matriz:
    for valor in linha:
        soma += valor

print("Soma:", soma)
```

**Como funciona:** o laço externo percorre as linhas; o interno percorre cada valor da linha. O acumulador soma todos os elementos.

## 12. Diagonal principal de matriz quadrada

```python
matriz = [
    [2, 4, 6],
    [1, 5, 8],
    [3, 7, 9]
]

soma = 0
for i in range(3):
    soma += matriz[i][i]

print("Soma da diagonal principal:", soma)
```

**Como funciona:** na diagonal principal, o índice da linha é igual ao índice da coluna: [0][0], [1][1], [2][2].

## 13. Arquivo CSV — leitura

```python
import csv

with open("alunos.csv", newline="", encoding="utf-8") as arquivo:
    leitor = csv.reader(arquivo)
    for linha in leitor:
        print(linha)
```

**Como funciona:** importa o módulo csv, abre o arquivo, cria um leitor e percorre cada linha. O arquivo deve estar no caminho indicado.

## 14. Arquivo CSV — gravação

```python
import csv

with open("notas.csv", "w", newline="", encoding="utf-8") as arquivo:
    escritor = csv.writer(arquivo)
    escritor.writerow(["Nome", "Nota"])
    escritor.writerow(["Ana", 8.5])
    escritor.writerow(["Bruno", 7.0])
```

**Como funciona:** o modo `w` cria ou substitui o arquivo; `writerow` grava uma linha por vez. Para acrescentar sem apagar o conteúdo, use o modo `a`.

## 15. Tratamento de erro — try e except

```python
try:
    numero = int(input("Digite um número inteiro: "))
    print("Dobro:", numero * 2)
except ValueError:
    print("Entrada inválida: digite um número inteiro.")
```

**Como funciona:** o Python tenta converter a entrada. Se o texto não representar um inteiro, ocorre ValueError e o except trata essa situação.

## 16. Conversão de unidades — fórmula

```python
metros = float(input("Distância em metros: "))
pes = metros * 3.28084
print(f"{metros} metros equivalem a {pes:.2f} pés.")
```

**Como funciona:** recebe uma medida, aplica o fator de conversão e apresenta o resultado arredondado para duas casas.

## 17. Menu simples — várias opções

```python
print("1 - Somar")
print("2 - Subtrair")
opcao = input("Escolha: ")

a = float(input("Primeiro número: "))
b = float(input("Segundo número: "))

if opcao == "1":
    print("Resultado:", a + b)
elif opcao == "2":
    print("Resultado:", a - b)
else:
    print("Opção inválida.")
```

**Como funciona:** apresenta opções, recebe a escolha e usa if/elif/else para executar a operação correspondente.

## 18. Ordenar uma lista

```python
numeros = [8, 2, 5, 1, 9]
numeros_ordenados = sorted(numeros)

print("Original:", numeros)
print("Ordenada:", numeros_ordenados)
```

**Como funciona:** `sorted` devolve uma nova lista ordenada, sem alterar a lista original.
