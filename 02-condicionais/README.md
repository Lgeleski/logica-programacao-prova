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

## Pratique
1. Leia um número e informe se é positivo, negativo ou zero.
2. Leia três notas e calcule a média; classifique como aprovado (média >= 7), recuperação (>= 5) ou reprovado.
3. Leia um ano e informe se é bissexto: divisível por 400, ou divisível por 4 e não por 100.
