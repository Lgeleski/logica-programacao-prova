# Folha de consulta rápida de Python

## Entrada e saída
```python
nome = input("Nome: ")
idade = int(input("Idade: "))
altura = float(input("Altura: "))
print(nome, idade, altura)
```

## Condicional
```python
if condicao:
    ...
elif outra_condicao:
    ...
else:
    ...
```

## Repetição
```python
for i in range(5):       # 0, 1, 2, 3, 4
    print(i)

contador = 0
while contador < 5:
    print(contador)
    contador += 1
```

## Função
```python
def somar(a, b):
    return a + b

resultado = somar(3, 4)
```

## Lista
```python
numeros = [10, 20, 30]
numeros.append(40)
numeros.remove(20)
print(numeros[0])
print(len(numeros))
```

## Dicionário
```python
aluno = {"nome": "Ana", "nota": 8.5}
print(aluno["nome"])
aluno["nota"] = 9
```

## Matriz
```python
matriz = [[1, 2], [3, 4]]
print(matriz[0][1])  # 2
```

## CSV
```python
import csv
with open("dados.csv", newline="", encoding="utf-8") as arquivo:
    leitor = csv.reader(arquivo)
    for linha in leitor:
        print(linha)
```

## Acumulador e contador
```python
soma = 0
contador = 0
for valor in [2, 5, 8]:
    soma += valor
    contador += 1
print(soma, contador)
```

## Comandos úteis
- `break`: interrompe o laço.
- `continue`: pula para a próxima repetição.
- `len(x)`: quantidade de elementos.
- `range(inicio, fim, passo)`: sequência de números; fim não incluído.
- `sum(lista)`: soma.
- `max(lista)` / `min(lista)`: maior / menor.
- `sorted(lista)`: cria uma lista ordenada.
- `append(x)`: adiciona ao final.
- `return`: devolve resultado de função.
