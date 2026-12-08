# Exercícios explicados passo a passo

## 1. Par ou ímpar
**Ideia:** um número é par quando o resto da divisão por 2 é zero.
```python
numero = int(input("Número: "))
if numero % 2 == 0:
    print("Par")
else:
    print("Ímpar")
```
Passos: ler inteiro → calcular resto → comparar com zero → mostrar resultado.

## 2. Maior de três números
```python
a = float(input("A: "))
b = float(input("B: "))
c = float(input("C: "))
maior = a
if b > maior:
    maior = b
if c > maior:
    maior = c
print("Maior:", maior)
```
Começamos supondo que A é o maior. Depois comparamos B e C com o maior atual.

## 3. Média de várias notas
```python
quantidade = int(input("Quantas notas? "))
soma = 0
for i in range(quantidade):
    nota = float(input(f"Nota {i + 1}: "))
    soma += nota
if quantidade > 0:
    print("Média:", soma / quantidade)
else:
    print("Informe pelo menos uma nota.")
```
O acumulador começa em zero e recebe cada nota. Ao final, divide pela quantidade.

## 4. Tabuada
```python
numero = int(input("Número: "))
for i in range(1, 11):
    print(f"{numero} x {i} = {numero * i}")
```
O for percorre 1 até 10. O limite final do range não é incluído.

## 5. Contagem com while
```python
contador = 1
while contador <= 5:
    print(contador)
    contador += 1
```
A variável precisa ser atualizada; sem isso, a condição pode permanecer verdadeira para sempre.

## 6. Fatorial
Fatorial de 5 = 5 × 4 × 3 × 2 × 1.
```python
n = int(input("Número não negativo: "))
if n < 0:
    print("Valor inválido")
else:
    fatorial = 1
    for i in range(1, n + 1):
        fatorial *= i
    print(fatorial)
```
Começa em 1 porque multiplicar por 1 não altera o resultado. O fatorial de zero é 1.

## 7. Somar elementos de uma lista
```python
valores = [4, 7, 2, 9]
soma = 0
for valor in valores:
    soma += valor
print("Soma:", soma)
```

## 8. Encontrar maior valor de uma lista
```python
valores = [4, 7, 2, 9]
maior = valores[0]
for valor in valores:
    if valor > maior:
        maior = valor
print("Maior:", maior)
```
A lista precisa ter pelo menos um elemento para acessar a posição zero.

## 9. Matriz 3×3 e soma
```python
matriz = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
soma = 0
for linha in matriz:
    for valor in linha:
        soma += valor
print("Soma:", soma)
```
O primeiro for percorre as linhas; o segundo percorre os valores de cada linha.

## 10. Classificação de qualidade do ar (exemplo de faixas)
```python
indice = int(input("Índice: "))
if indice < 0:
    print("Índice inválido")
elif indice <= 50:
    print("Boa")
elif indice <= 100:
    print("Moderada")
elif indice <= 150:
    print("Ruim")
elif indice <= 200:
    print("Muito ruim")
else:
    print("Péssima")
```
As condições são avaliadas de cima para baixo. Depois de uma condição verdadeira, as demais não são executadas.
