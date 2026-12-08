# 10 — Exercícios resolvidos

Tente resolver cada questão antes de consultar a solução.

## 1. Par ou ímpar
```python
numero = int(input("Número: "))
if numero % 2 == 0:
    print("Par")
else:
    print("Ímpar")
```
O operador módulo (`%`) retorna o resto da divisão. Resto zero por 2 significa número par.

## 2. Média de três notas
```python
n1 = float(input("Nota 1: "))
n2 = float(input("Nota 2: "))
n3 = float(input("Nota 3: "))
media = (n1 + n2 + n3) / 3

if media >= 7:
    situacao = "Aprovado"
elif media >= 5:
    situacao = "Recuperação"
else:
    situacao = "Reprovado"

print(f"Média: {media:.2f} — {situacao}")
```

## 3. Soma de 1 até N
```python
n = int(input("Digite N: "))
soma = 0
for numero in range(1, n + 1):
    soma += numero
print("Soma:", soma)
```

## 4. Maior valor de uma lista
```python
valores = [8, 3, 12, 5, 10]
maior = valores[0]
for valor in valores:
    if valor > maior:
        maior = valor
print("Maior:", maior)
```

## 5. Contar vogais
```python
texto = input("Texto: ").lower()
contador = 0
for letra in texto:
    if letra in "aeiou":
        contador += 1
print("Vogais:", contador)
```

## 6. Soma de uma matriz
```python
matriz = [[1, 2, 3], [4, 5, 6]]
soma = 0
for linha in matriz:
    for numero in linha:
        soma += numero
print("Soma:", soma)
```

## 7. Função para calcular média
```python
def calcular_media(notas):
    if len(notas) == 0:
        return 0
    return sum(notas) / len(notas)

print(calcular_media([7, 8, 9]))
```

## 8. Divisão segura
```python
try:
    a = float(input("Primeiro número: "))
    b = float(input("Segundo número: "))
    resultado = a / b
except ValueError:
    print("Digite números válidos.")
except ZeroDivisionError:
    print("Não é possível dividir por zero.")
else:
    print("Resultado:", resultado)
```
