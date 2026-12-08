# 07 — Listas, tuplas e dicionários

Essas estruturas armazenam coleções de valores.

## Listas
Listas são ordenadas e mutáveis: podem ser alteradas depois da criação.

```python
numeros = [10, 20, 30]
numeros.append(40)       # adiciona ao final
numeros.insert(0, 5)     # adiciona na posição 0
numeros.remove(20)       # remove o valor 20
ultimo = numeros.pop()   # remove e retorna o último
print(numeros[0])        # primeiro elemento
print(len(numeros))      # quantidade
```

Índices começam em 0. Índice -1 representa o último elemento. Fatiamento: `lista[inicio:fim]`, sem incluir o fim.

Métodos úteis:
- `append(x)`: adiciona um item.
- `extend(outra)`: adiciona vários itens.
- `sort()`: ordena a lista original.
- `sorted(lista)`: devolve uma nova lista ordenada.
- `reverse()`: inverte a ordem original.
- `count(x)`: conta ocorrências.
- `index(x)`: encontra a primeira posição.

## Tuplas
Tuplas são ordenadas e imutáveis.

```python
coordenada = (10, 20)
print(coordenada[0])
```

Use tuplas quando os valores formam um conjunto que não deve ser alterado. Uma tupla de um único elemento precisa de vírgula: `(5,)`.

## Dicionários
Guardam pares de chave e valor. São mutáveis e acessados pela chave.

```python
aluno = {"nome": "Ana", "idade": 16}
print(aluno["nome"])
aluno["nota"] = 8.5
aluno["idade"] = 17
print(aluno.get("turma", "Não informada"))
```

Métodos:
- `keys()`: chaves.
- `values()`: valores.
- `items()`: pares.
- `get(chave, padrão)`: consulta sem gerar erro se a chave não existir.
- `pop(chave)`: remove e retorna o valor.

Percorrendo:
```python
for chave, valor in aluno.items():
    print(chave, valor)
```

## Comparação
| Estrutura | Ordenada | Mutável | Acesso |
|---|---|---|---|
| Lista | Sim | Sim | Índice |
| Tupla | Sim | Não | Índice |
| Dicionário | Mantém ordem de inserção | Sim | Chave |

## Mais exemplos de coleções

### Percorrer lista e calcular total
```python
precos = [10.5, 20.0, 7.5]
total = 0
for preco in precos:
    total += preco
print("Total:", total)
```

### Filtrar valores de uma lista
```python
numeros = [3, 8, 11, 14, 17, 20]
pares = []
for numero in numeros:
    if numero % 2 == 0:
        pares.append(numero)
print(pares)
```

### Tupla de coordenadas
```python
ponto = (10, 25)
x = ponto[0]
y = ponto[1]
print("X:", x, "Y:", y)
```
A tupla permite consultar os valores, mas não alterar seus elementos.

### Percorrer dicionário
```python
produto = {"nome": "Caderno", "preco": 18.9, "estoque": 12}
for chave, valor in produto.items():
    print(chave, ":", valor)
```
O método items fornece cada chave junto com seu valor.
