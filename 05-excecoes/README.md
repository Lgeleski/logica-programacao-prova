# 05 — Tratamento de exceções

Exceções são erros que acontecem durante a execução. O tratamento permite lidar com situações inesperadas sem encerrar o programa de forma abrupta.

## try e except
```python
try:
    numero = int(input("Digite um inteiro: "))
    print(numero * 2)
except ValueError:
    print("Digite um número inteiro válido.")
```

O código dentro de `try` é tentado. Se ocorrer uma exceção correspondente, o bloco `except` é executado.

## finally
O bloco `finally` é executado ocorrendo erro ou não. É usado, por exemplo, para finalizar uma operação.

```python
try:
    arquivo = open("dados.txt", "r", encoding="utf-8")
    print(arquivo.read())
except FileNotFoundError:
    print("Arquivo não encontrado.")
finally:
    print("Operação finalizada.")
```

## else
O bloco `else` executa quando não ocorre exceção no `try`.

```python
try:
    idade = int(input("Idade: "))
except ValueError:
    print("Valor inválido.")
else:
    print("Idade registrada:", idade)
```

## Exceções comuns
- `ValueError`: valor incompatível com a conversão ou operação.
- `ZeroDivisionError`: divisão por zero.
- `FileNotFoundError`: arquivo não encontrado.
- `IndexError`: índice fora dos limites de uma sequência.
- `KeyError`: chave inexistente em um dicionário.

## Boas práticas
Trate erros específicos sempre que possível. Evite usar `except:` sem especificar o erro, pois isso pode esconder problemas do programa.

## Pratique
Faça um programa que leia dois números e divida o primeiro pelo segundo, tratando entrada inválida e divisão por zero.
