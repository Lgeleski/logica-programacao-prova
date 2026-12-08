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

## Pratique
1. Crie uma lista com cinco números e mostre a soma e a média.
2. Crie uma tupla com três cidades e mostre a segunda.
3. Crie um dicionário para armazenar nome, idade e curso de uma pessoa.
