# Fundamentos de Python — do zero

## 1. Primeiro programa
```python
print("Olá, mundo!")
```
`print()` mostra informações na tela.

## 2. Variáveis
Uma variável guarda um valor. O sinal `=` atribui um valor.
```python
nome = "Ana"
idade = 16
altura = 1.65
```
Escolha nomes claros: `nota_final`, `quantidade`, `preco_produto`.

## 3. Tipos principais
- `int`: número inteiro, como 10.
- `float`: número decimal, como 7.5.
- `str`: texto, como "Python".
- `bool`: verdadeiro ou falso (`True` / `False`).

Confira o tipo com `type(valor)`.

## 4. Entrada de dados
`input()` sempre devolve texto.
```python
nome = input("Nome: ")
idade = int(input("Idade: "))
peso = float(input("Peso: "))
```
Conversões: `int()`, `float()`, `str()`.

## 5. Operadores aritméticos
| Operador | Significado | Exemplo |
|---|---|---|
| + | soma | 5 + 2 = 7 |
| - | subtração | 5 - 2 = 3 |
| * | multiplicação | 5 * 2 = 10 |
| / | divisão | 5 / 2 = 2.5 |
| // | divisão inteira | 5 // 2 = 2 |
| % | resto | 5 % 2 = 1 |
| ** | potência | 5 ** 2 = 25 |

O resto `%` é muito usado para descobrir se um número é par: `numero % 2 == 0`.

## 6. Operadores relacionais
`==` igual; `!=` diferente; `>` maior; `<` menor; `>=` maior ou igual; `<=` menor ou igual. O resultado é booleano.

## 7. Operadores lógicos
- `and`: as duas condições precisam ser verdadeiras.
- `or`: pelo menos uma condição precisa ser verdadeira.
- `not`: inverte verdadeiro/falso.

Exemplo: `idade >= 16 and idade <= 18`.

## 8. Comentários e formatação
`#` inicia comentário.
```python
nome = "Lia"
print(f"Olá, {nome}!")
print("Total: R$", round(12.567, 2))
```
F-string permite colocar variáveis entre chaves. `round()` arredonda.

## 9. Ordem de execução
Python executa normalmente de cima para baixo. Primeiro recebe os dados, depois calcula e então mostra o resultado.

## Exercício guiado: calcular área de retângulo
1. Entradas: largura e altura.
2. Processamento: área = largura × altura.
3. Saída: mostrar área.
```python
largura = float(input("Largura: "))
altura = float(input("Altura: "))
area = largura * altura
print("Área:", area)
```

## Pratique
1. Leia dois números e mostre soma, subtração, multiplicação e divisão.
2. Leia um número e mostre seu dobro e seu quadrado.
3. Leia preço e quantidade e calcule o total.
4. Converta metros para pés multiplicando por 3.28084.
