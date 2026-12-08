# 08 — Matrizes

Uma matriz é uma estrutura bidimensional, organizada em linhas e colunas. Em Python, pode ser representada por uma lista de listas.

## Criando uma matriz
```python
matriz = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
```

Acessando elementos:
- `matriz[0]`: primeira linha.
- `matriz[1][2]`: segunda linha, terceira coluna (valor 6).
- Índices começam em zero.

## Percorrendo com laços aninhados
```python
for linha in matriz:
    for valor in linha:
        print(valor, end=" ")
    print()
```

Com índices:
```python
for i in range(len(matriz)):
    for j in range(len(matriz[i])):
        print(matriz[i][j], end=" ")
    print()
```

## Lendo uma matriz
```python
linhas = 2
colunas = 3
matriz = []

for i in range(linhas):
    linha = []
    for j in range(colunas):
        valor = int(input(f"Valor [{i}][{j}]: "))
        linha.append(valor)
    matriz.append(linha)

print(matriz)
```

## Soma dos elementos
```python
soma = 0
for linha in matriz:
    for valor in linha:
        soma += valor
print("Soma:", soma)
```

## Diagonais de uma matriz quadrada
- Diagonal principal: elementos em que `i == j`.
- Diagonal secundária: elementos em que `i + j == n - 1`, para matriz quadrada de ordem `n`.

```python
n = 3
principal = 0
for i in range(n):
    principal += matriz[i][i]
print(principal)
```

## Cuidados
- A primeira posição indica a linha; a segunda, a coluna.
- Uma matriz com 2 linhas e 3 colunas tem 2 listas internas, cada uma com 3 elementos.
- Evite criar linhas repetindo a mesma lista, como `[[0] * 3] * 2`, pois as linhas ficam ligadas. Prefira `[[0 for _ in range(3)] for _ in range(2)]`.

## Mais exemplos de matrizes

### Exibir matriz com índices
```python
matriz = [[10, 20], [30, 40]]
for i in range(2):
    for j in range(2):
        print(f"Posição [{i}][{j}] = {matriz[i][j]}")
```
O primeiro índice percorre linhas e o segundo percorre colunas.

### Somar cada linha
```python
matriz = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
for i in range(len(matriz)):
    soma_linha = 0
    for j in range(len(matriz[i])):
        soma_linha += matriz[i][j]
    print(f"Soma da linha {i}:", soma_linha)
```
O acumulador é reiniciado para cada linha.

### Somar duas matrizes
```python
a = [[1, 2], [3, 4]]
b = [[5, 6], [7, 8]]
resultado = [[0, 0], [0, 0]]

for i in range(2):
    for j in range(2):
        resultado[i][j] = a[i][j] + b[i][j]

for linha in resultado:
    print(linha)
```
Somamos os elementos que ocupam a mesma posição nas duas matrizes.
