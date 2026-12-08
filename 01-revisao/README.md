# 01 — Fundamentos e revisão

## 1. Algoritmo
Um algoritmo é uma sequência finita e organizada de passos para resolver um problema. Um bom algoritmo tem entrada, processamento e saída.

Exemplo: calcular a média de duas notas.
1. Ler a primeira nota.
2. Ler a segunda nota.
3. Somar as notas e dividir por 2.
4. Mostrar a média.

## 2. Variáveis e tipos
Uma variável guarda um valor que pode ser utilizado e alterado durante o programa.

| Tipo | Uso | Exemplo |
|---|---|---|
| int | Número inteiro | `idade = 16` |
| float | Número decimal | `altura = 1.75` |
| str | Texto | `nome = "Ana"` |
| bool | Verdadeiro ou falso | `aprovado = True` |

Python identifica o tipo pelo valor atribuído. Use `type(valor)` para consultar o tipo.

## 3. Entrada e saída
- `input()`: recebe dados digitados. O retorno é texto.
- `print()`: mostra informações na tela.
- `int()`, `float()` e `str()`: convertem tipos.

```python
nome = input("Nome: ")
idade = int(input("Idade: "))
print(f"{nome} tem {idade} anos.")
```

## 4. Operadores
Aritméticos:
- `+` soma; `-` subtração; `*` multiplicação; `/` divisão.
- `//` divisão inteira; `%` resto da divisão; `**` potência.

Relacionais: `==`, `!=`, `>`, `<`, `>=`, `<=`. O resultado é `True` ou `False`.

Lógicos:
- `and`: todas as condições precisam ser verdadeiras.
- `or`: pelo menos uma condição precisa ser verdadeira.
- `not`: inverte o resultado lógico.

Atenção: `=` atribui um valor; `==` compara dois valores.

## 5. Comentários e indentação
Comentários começam com `#`. A indentação (espaços no início da linha) define os blocos de código em Python.

```python
# Este é um comentário
numero = 10
if numero > 0:
    print("Positivo")
```

## 6. Conversão e cuidados
`input()` sempre retorna uma string. Para fazer cálculos, converta o valor. Uma conversão inválida pode gerar `ValueError`.

```python
valor = float(input("Digite um valor: "))
print(valor * 2)
```

## Checklist
- [ ] Sei diferenciar variável e constante.
- [ ] Reconheço os tipos int, float, str e bool.
- [ ] Sei usar input, print e conversões.
- [ ] Diferencio atribuição, comparação e operadores lógicos.
