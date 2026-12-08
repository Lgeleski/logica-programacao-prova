# Algoritmos, pseudocódigo e fluxogramas

## O que é algoritmo?
É uma sequência finita e organizada de passos para resolver um problema. Uma receita é um exemplo cotidiano.

## Três partes de muitos algoritmos
1. Entrada: dados recebidos.
2. Processamento: operações realizadas.
3. Saída: resultado apresentado.

## Pseudocódigo
É uma forma de escrever a lógica sem depender da sintaxe de uma linguagem.
```text
INÍCIO
  LEIA nota1
  LEIA nota2
  media <- (nota1 + nota2) / 2
  ESCREVA media
FIM
```

## Fluxograma: símbolos mais comuns
- Oval: início ou fim.
- Retângulo: processamento.
- Paralelogramo: entrada ou saída.
- Losango: decisão, com caminhos como sim/não.
- Setas: direção do fluxo.

## Exemplo de decisão
Problema: verificar aprovação com média mínima 7.
1. Ler média.
2. Perguntar se média >= 7.
3. Se sim, mostrar Aprovado.
4. Caso contrário, mostrar Em recuperação ou Reprovado, conforme a regra definida.

```python
media = float(input("Média: "))
if media >= 7:
    print("Aprovado")
else:
    print("Não aprovado")
```

## Como planejar antes de codificar
- Reescreva o problema com suas palavras.
- Liste entradas, regras e saídas.
- Resolva manualmente um exemplo pequeno.
- Escolha sequência, decisão, repetição ou coleção.
- Só então escreva o código.
