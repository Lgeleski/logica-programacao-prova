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

## Pratique
1. Crie uma matriz 3x3 e mostre todos os elementos.
2. Calcule a soma de cada linha.
3. Some os elementos da diagonal principal.
