# 03 — Estruturas de repetição

Laços repetem instruções. Escolha o tipo de laço conforme o problema.

## for
Usado quando é possível percorrer uma sequência ou definir uma quantidade de repetições.

```python
for numero in range(1, 6):
    print(numero)
```

`range(inicio, fim, passo)` não inclui o valor final. Exemplos:
- `range(5)`: 0, 1, 2, 3, 4.
- `range(1, 6)`: 1, 2, 3, 4, 5.
- `range(10, 0, -2)`: 10, 8, 6, 4, 2.

Percorrendo uma lista:
```python
nomes = ["Ana", "Bia", "Caio"]
for nome in nomes:
    print(nome)
```

## while
Repete enquanto a condição for verdadeira. É útil quando não se sabe previamente quantas repetições serão necessárias.

```python
senha = ""
while senha != "python123":
    senha = input("Senha: ")
print("Acesso liberado")
```

Garanta que a condição possa se tornar falsa para evitar um laço infinito.

## break e continue
- `break`: encerra o laço imediatamente.
- `continue`: pula para a próxima repetição.

```python
for n in range(1, 10):
    if n == 5:
        continue
    if n == 8:
        break
    print(n)
```

## Acumuladores e contadores
Contador aumenta geralmente de 1 em 1. Acumulador guarda uma soma ou outro total.

```python
soma = 0
for i in range(4):
    valor = float(input("Valor: "))
    soma += valor
print("Soma:", soma)
print("Média:", soma / 4)
```

## Laços aninhados
Um laço dentro de outro é útil para tabelas e matrizes. Para cada repetição do laço externo, o interno executa todo o seu ciclo.

## Mais exemplos de repetição

### Contagem regressiva
```python
for numero in range(10, 0, -1):
    print(numero)
print("Fim!")
```
O terceiro argumento do range define o passo; -1 faz a contagem diminuir.

### Somar apenas números pares
```python
soma = 0
for numero in range(1, 11):
    if numero % 2 == 0:
        soma += numero
print("Soma dos pares:", soma)
```
O for percorre os números; o if seleciona os pares; o acumulador soma os escolhidos.

### Ler até digitar zero
```python
soma = 0
numero = int(input("Número (0 encerra): "))
while numero != 0:
    soma += numero
    numero = int(input("Número (0 encerra): "))
print("Soma:", soma)
```
O valor é lido antes do while e atualizado dentro dele, permitindo que a condição mude.

### Tabuada com laço
```python
n = int(input("Número: "))
for i in range(1, 11):
    print(f"{n} x {i} = {n * i}")
```
Cada repetição usa um multiplicador diferente.
