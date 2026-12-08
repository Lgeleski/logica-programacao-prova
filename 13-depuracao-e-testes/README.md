# Depuração, testes e erros comuns

Depurar é encontrar e corrigir a causa de um problema no programa.

## Tipos de erro
- Sintaxe: código escrito fora das regras, como esquecer parêntese ou dois-pontos.
- Execução: acontece enquanto o programa roda, como dividir por zero.
- Lógica: programa roda, mas calcula ou decide errado.

## Leitura de erros
Observe:
1. Tipo do erro (por exemplo, `ValueError`).
2. Linha indicada.
3. Operação que estava sendo realizada.
4. Valor recebido naquele momento.

## Técnica de rastreamento
Use valores pequenos e acompanhe as variáveis:
```python
soma = 0
for numero in [2, 4, 6]:
    soma += numero
    print("Número:", numero, "Soma:", soma)
```
Acompanhar a saída ajuda a descobrir em qual repetição o valor ficou incorreto.

## Testes importantes
- Caso comum: entrada esperada.
- Limite: zero, mínimo ou máximo permitido.
- Inválido: opção inexistente ou valor fora da regra.
- Repetição: nenhum item, um item e vários itens.
- Lista: vazia, com um elemento e com vários.

## Exemplo: evitar divisão por zero
```python
divisor = float(input("Divisor: "))
if divisor == 0:
    print("Não é possível dividir por zero.")
else:
    dividendo = float(input("Dividendo: "))
    print("Resultado:", dividendo / divisor)
```

## Boas práticas
- Use nomes que expliquem o conteúdo.
- Separe o código em partes.
- Evite repetir código desnecessariamente.
- Teste após cada mudança.
- Não esconda erros: entenda a causa antes de corrigir.
