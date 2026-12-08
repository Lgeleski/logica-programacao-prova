# 04 — Funções e procedimentos

Funções organizam o programa em partes reutilizáveis. Em Python, são definidas com `def`.

## Função sem parâmetro
```python
def saudacao():
    print("Bem-vindo!")

saudacao()
```

## Parâmetros e argumentos
Parâmetro é a variável declarada na definição; argumento é o valor enviado na chamada.

```python
def apresentar(nome):
    print(f"Olá, {nome}!")

apresentar("Lucas")
```

## return
`return` devolve um resultado para quem chamou a função. Não é a mesma coisa que `print`: imprimir mostra na tela; retornar permite reutilizar o valor.

```python
def somar(a, b):
    return a + b

resultado = somar(4, 6)
print(resultado)
```

## Parâmetro padrão
```python
def potencia(numero, expoente=2):
    return numero ** expoente

print(potencia(5))     # 25
print(potencia(5, 3))  # 125
```

## Escopo
Variáveis criadas dentro de uma função são locais. Em geral, prefira receber dados por parâmetros e devolver resultados com `return`, em vez de depender de variáveis globais.

## Procedimento e função
Em alguns materiais, procedimento é uma rotina que executa uma tarefa sem devolver um resultado. Em Python, isso pode ser uma função que não usa `return` explícito (ela retorna `None`).

## Pratique
1. Crie uma função que receba dois números e retorne o maior.
2. Crie uma função que receba uma nota e retorne "Aprovado" ou "Reprovado".
3. Crie uma função que calcule a área de um círculo: `pi * raio ** 2`.
