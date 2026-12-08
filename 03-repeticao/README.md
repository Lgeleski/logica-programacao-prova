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

## Pratique
1. Mostre os números de 1 a 100.
2. Some os números pares de 1 a 50.
3. Leia números até o usuário digitar 0 e conte quantos foram positivos.
4. Mostre a tabuada de um número.
