# Guia detalhado: como construir programas passo a passo

Este guia ensina o raciocínio por trás dos principais tipos de programas. Os códigos estão também em arquivos separados na pasta `exemplos-python`.

## 1. Programa de entrada, cálculo e saída

Exemplo: média de duas notas.

**Planejamento**
- Entrada: duas notas.
- Processamento: somar e dividir por dois.
- Saída: média.

**Construção linha por linha**
```python
nota1 = float(input("Primeira nota: "))
nota2 = float(input("Segunda nota: "))
media = (nota1 + nota2) / 2
print("Média:", media)
```
1. `input()` pede que a pessoa digite um valor.
2. `float()` transforma o texto digitado em número decimal.
3. As notas são guardadas nas variáveis.
4. A fórmula calcula a média.
5. `print()` mostra o resultado.

Teste: notas 6 e 8 devem resultar em média 7.

## 2. Como construir uma decisão (if/elif/else)

Exemplo: classificar uma nota.
```python
nota = float(input("Nota: "))
if nota >= 7:
    print("Aprovado")
elif nota >= 5:
    print("Recuperação")
else:
    print("Reprovado")
```
1. Leia a nota.
2. O Python verifica primeiro se nota é maior ou igual a 7.
3. Se for, executa o primeiro bloco e ignora os demais.
4. Se não for, verifica se é maior ou igual a 5.
5. Se nenhuma condição for verdadeira, executa o else.

A ordem importa: coloque primeiro a condição mais exigente. Os blocos precisam de indentação.

## 3. Como construir um for

Exemplo: mostrar números de 1 a 5.
```python
for numero in range(1, 6):
    print(numero)
```
1. `range(1, 6)` produz 1, 2, 3, 4 e 5.
2. A cada repetição, um número é colocado na variável `numero`.
3. O print mostra o número atual.
4. Quando não há mais valores, o laço termina.

Atenção: o limite final do range não é incluído.

## 4. Como construir um while

Exemplo: pedir senha até acertar (senha demonstrativa).
```python
senha = ""
while senha != "python123":
    senha = input("Digite a senha de teste: ")
print("Acesso de demonstração liberado")
```
1. Crie a variável antes do while.
2. O while verifica se a condição é verdadeira.
3. Enquanto for diferente da senha de teste, pede novamente.
4. Quando a condição fica falsa, sai do laço.

Um while precisa de algo que possa alterar a condição. Caso contrário, pode repetir sem parar.

## 5. Como criar acumulador e contador

Acumulador guarda uma soma; contador registra quantas vezes algo aconteceu.
```python
soma = 0
contador = 0
for i in range(4):
    valor = float(input("Valor: "))
    soma += valor
    contador += 1
print("Soma:", soma)
print("Quantidade:", contador)
print("Média:", soma / contador)
```
- Comece a soma em zero.
- A cada valor, some ao acumulador.
- A cada entrada, aumente o contador.
- No final, divida soma por quantidade.

## 6. Como criar uma função

```python
def calcular_area(base, altura):
    area = base * altura
    return area

resultado = calcular_area(5, 3)
print(resultado)
```
1. `def` inicia a definição da função.
2. O nome escolhido é `calcular_area`.
3. Base e altura são parâmetros.
4. A função calcula a área.
5. `return` devolve o resultado.
6. A chamada envia os valores 5 e 3.
7. O resultado é guardado e mostrado.

Diferença: `print` mostra algo; `return` devolve um valor para o programa.

## 7. Como construir e percorrer uma lista

```python
numeros = []
for i in range(3):
    valor = int(input("Número: "))
    numeros.append(valor)

for numero in numeros:
    print(numero)
```
1. Os colchetes criam uma lista vazia.
2. O primeiro for repete três vezes.
3. `append()` adiciona cada valor ao final.
4. O segundo for percorre os elementos guardados.

Índices começam em zero: primeiro elemento é `numeros[0]`.

## 8. Como construir uma matriz

Uma matriz é uma lista que contém outras listas.
```python
matriz = []
for i in range(2):
    linha = []
    for j in range(3):
        valor = int(input(f"Posição [{i}][{j}]: "))
        linha.append(valor)
    matriz.append(linha)

for linha in matriz:
    print(linha)
```
1. O laço externo cria duas linhas.
2. Para cada linha, cria uma lista vazia.
3. O laço interno recebe três valores para aquela linha.
4. Cada valor entra na linha com append.
5. A linha pronta é adicionada à matriz.
6. No final, cada linha é exibida.

Acesso: `matriz[linha][coluna]`. Por exemplo, `matriz[0][1]` é primeira linha, segunda coluna.

## 9. Como somar os elementos de uma matriz

```python
soma = 0
for linha in matriz:
    for valor in linha:
        soma += valor
print(soma)
```
O laço externo visita cada linha; o interno visita cada valor daquela linha. O acumulador recebe todos os valores.

## 10. Como ler um arquivo CSV

Um CSV guarda dados em formato de tabela, normalmente separados por vírgulas ou ponto e vírgula.
```python
import csv

with open("alunos.csv", newline="", encoding="utf-8") as arquivo:
    leitor = csv.reader(arquivo)
    for linha in leitor:
        print(linha)
```
1. Importe o módulo csv.
2. Abra o arquivo com `open`.
3. `with` garante o fechamento correto do arquivo.
4. `csv.reader` interpreta as linhas.
5. O for percorre e mostra cada linha.

O arquivo precisa estar no caminho indicado. Se houver cabeçalho, ele também será lido como primeira linha.

## 11. Como tratar entradas inválidas

```python
try:
    idade = int(input("Idade: "))
    print(idade)
except ValueError:
    print("Digite um número inteiro.")
```
O bloco try tenta executar a conversão. Se o texto não puder virar inteiro, ocorre ValueError e o except apresenta uma mensagem em vez de encerrar com aquele erro não tratado.

## 12. Como testar qualquer programa
1. Escolha uma entrada pequena.
2. Calcule manualmente o resultado esperado.
3. Execute o programa.
4. Compare o resultado.
5. Teste limites e entradas inválidas.
6. Corrija e repita.

## 13. Como interpretar um enunciado de prova
- “Leia/receba”: provavelmente use input.
- “Calcule”: crie uma expressão e guarde o resultado.
- “Verifique/se”: use uma condição.
- “Enquanto”: considere while.
- “Para cada/repita N vezes”: considere for.
- “Armazene vários”: considere lista.
- “Linhas e colunas”: considere matriz.
- “Crie uma função”: use def e avalie se precisa de return.
- “Leia/grave arquivo”: considere open ou csv.

Essas palavras são pistas, não regras absolutas. Leia o enunciado inteiro e identifique entradas, processamento e saídas.
