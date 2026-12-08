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

## Mais exemplos de funções

### Função que calcula média
```python
def calcular_media(nota1, nota2):
    return (nota1 + nota2) / 2

media = calcular_media(8, 6)
print(media)
```
Recebe dois parâmetros e devolve a média.

### Função que classifica nota
```python
def classificar_nota(nota):
    if nota >= 7:
        return "Aprovado"
    elif nota >= 5:
        return "Recuperação"
    return "Reprovado"

print(classificar_nota(8.5))
```
A função pode conter condicionais e retornar textos diferentes.

### Função sem retorno explícito
```python
def mostrar_linha():
    print("--------------------")

mostrar_linha()
print("Relatório")
mostrar_linha()
```
Ela executa uma ação na tela. Sem return explícito, retorna None.

### Função com parâmetro padrão
```python
def saudacao(nome, mensagem="Olá"):
    print(f"{mensagem}, {nome}!")

saudacao("Ana")
saudacao("Bruno", "Bom dia")
```
Se a mensagem não for informada, usa o valor padrão.
