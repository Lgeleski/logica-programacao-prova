# 02 — Estruturas condicionais

As condicionais permitem executar blocos diferentes conforme uma condição.

## if
Executa o bloco quando a condição é verdadeira.

```python
idade = 18
if idade >= 18:
    print("Maior de idade")
```

## if e else
O `else` executa quando a condição do `if` é falsa.

```python
numero = int(input("Número: "))
if numero % 2 == 0:
    print("Par")
else:
    print("Ímpar")
```

## if, elif e else
Use `elif` para testar outras possibilidades. As condições são avaliadas de cima para baixo; o primeiro bloco verdadeiro é executado.

```python
nota = float(input("Nota: "))
if nota >= 7:
    print("Aprovado")
elif nota >= 5:
    print("Recuperação")
else:
    print("Reprovado")
```

## Condições compostas
```python
idade = int(input("Idade: "))
tem_autorizacao = input("Tem autorização? (s/n): ").lower()

if idade >= 16 and tem_autorizacao == "s":
    print("Condição atendida")
else:
    print("Condição não atendida")
```

## Condicionais aninhadas
É possível colocar um `if` dentro de outro, mas evite aninhamentos desnecessários.

## Erros comuns
- Usar `=` em vez de `==` numa comparação.
- Esquecer os dois-pontos `:`.
- Errar a indentação.
- Colocar condições em ordem inadequada. Exemplo: testar `nota >= 5` antes de `nota >= 7` pode classificar incorretamente uma nota 8.

## Mais exemplos de condicionais

### Positivo, negativo ou zero
```python
numero = float(input("Número: "))
if numero > 0:
    print("Positivo")
elif numero < 0:
    print("Negativo")
else:
    print("Zero")
```
As três possibilidades são verificadas em sequência.

### Ano bissexto
```python
ano = int(input("Ano: "))
if ano % 400 == 0 or (ano % 4 == 0 and ano % 100 != 0):
    print("Bissexto")
else:
    print("Não é bissexto")
```
O operador `and` combina condições que precisam ser verdadeiras; `or` permite uma alternativa.

### Desconto por valor de compra
```python
valor = float(input("Valor da compra: "))
if valor >= 200:
    desconto = 0.10
elif valor >= 100:
    desconto = 0.05
else:
    desconto = 0
total = valor * (1 - desconto)
print(f"Total: R$ {total:.2f}")
```
A condição mais alta vem primeiro para que o desconto correto seja aplicado.
