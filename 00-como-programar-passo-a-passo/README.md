# Como criar um programa do zero — passo a passo

Este roteiro serve para praticamente qualquer exercício de lógica.

## 1. Leia o enunciado com atenção
Identifique o que o programa precisa fazer. Circule verbos como calcular, mostrar, contar, comparar, validar, ordenar e repetir.

## 2. Descubra as entradas
Pergunte: quais dados o usuário precisa informar? Exemplos: idade, preço, nota, quantidade, nome.

## 3. Descubra o processamento
É a regra que transforma as entradas no resultado. Exemplo: média = (nota1 + nota2) / 2.

## 4. Descubra as saídas
O que deve aparecer na tela? Resultado, mensagem, classificação ou lista.

## 5. Monte o algoritmo em português
Exemplo:
1. Ler duas notas.
2. Somar as notas.
3. Dividir por dois.
4. Mostrar a média.

## 6. Traduza para Python
```python
nota1 = float(input("Primeira nota: "))
nota2 = float(input("Segunda nota: "))
media = (nota1 + nota2) / 2
print("Média:", media)
```

## 7. Teste com valores conhecidos
Para notas 7 e 9, a média deve ser 8. Se o resultado for diferente, revise a fórmula.

## 8. Teste os limites
Teste zero, valores negativos quando fizer sentido, números grandes, texto inesperado e opções inválidas.

## 9. Corrija e teste novamente
Leia a mensagem de erro. Confira nomes de variáveis, parênteses, dois-pontos, indentação e tipos de dados.

## Modelo mental: entrada → processamento → saída
- Entrada: recebe dados com `input()`.
- Processamento: calcula, compara, percorre ou organiza.
- Saída: apresenta com `print()`.

## Como escolher a estrutura
- Cálculo simples em sequência: comandos sequenciais.
- Decisão entre caminhos: `if/elif/else`.
- Repetir uma quantidade conhecida: `for`.
- Repetir até uma condição mudar: `while`.
- Código que será reutilizado: função.
- Vários valores relacionados: lista, tupla ou dicionário.
- Linhas e colunas: matriz.
- Dados salvos em arquivo: CSV.

## Exemplo completo: conversor de temperatura
Problema: ler Celsius e converter para Fahrenheit.
Fórmula: F = C × 9/5 + 32.
```python
celsius = float(input("Temperatura em Celsius: "))
fahrenheit = celsius * 9 / 5 + 32
print(f"{celsius:.1f} °C equivalem a {fahrenheit:.1f} °F")
```

## Erros comuns
- Usar `input()` sem converter: ele retorna texto.
- Esquecer `:` depois de if, for, while e def.
- Errar a indentação: o bloco precisa estar recuado.
- Usar `=` para comparar: comparação é `==`.
- Criar uma condição que nunca termina em um while.
- Esquecer de atualizar contador ou acumulador.

## Checklist antes de entregar
- [ ] Entendi as entradas e saídas.
- [ ] Escolhi a estrutura correta.
- [ ] Usei os tipos de dados adequados.
- [ ] Testei um caso normal e um caso limite.
- [ ] Conferi a indentação e os nomes.
- [ ] O programa mostra exatamente o que foi pedido.
