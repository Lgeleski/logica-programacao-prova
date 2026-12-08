# 09 — Arquivos CSV

CSV significa *Comma-Separated Values* (valores separados por delimitadores). É um formato de texto usado para armazenar dados em tabelas.

## Exemplo de arquivo
Arquivo `alunos.csv`:
```csv
nome,idade,nota
Ana,16,8.5
Bruno,17,7.0
```

## Lendo CSV com o módulo csv
```python
import csv

with open("alunos.csv", "r", newline="", encoding="utf-8") as arquivo:
    leitor = csv.DictReader(arquivo)
    for linha in leitor:
        print(linha["nome"], linha["nota"])
```

`DictReader` transforma cada registro em um dicionário usando o cabeçalho como chave.

## Escrevendo CSV
```python
import csv

dados = [
    ["nome", "idade"],
    ["Ana", 16],
    ["Bruno", 17]
]

with open("saida.csv", "w", newline="", encoding="utf-8") as arquivo:
    escritor = csv.writer(arquivo)
    escritor.writerows(dados)
```

## Usando DictWriter
```python
import csv

alunos = [
    {"nome": "Ana", "nota": 8.5},
    {"nome": "Bruno", "nota": 7.0}
]

with open("notas.csv", "w", newline="", encoding="utf-8") as arquivo:
    campos = ["nome", "nota"]
    escritor = csv.DictWriter(arquivo, fieldnames=campos)
    escritor.writeheader()
    escritor.writerows(alunos)
```

## Cuidados
- Use `with open(...)` para fechar o arquivo automaticamente.
- `newline=""` evita linhas em branco extras em algumas plataformas.
- Use `encoding="utf-8"` para lidar melhor com acentos.
- Valores lidos do CSV são textos; converta para `int` ou `float` antes de calcular.
- Em alguns programas, o separador é ponto e vírgula (`;`); nesse caso, informe `delimiter=";"`.

## Mais exemplos de CSV

### Ler CSV com cabeçalho como dicionário
```python
import csv

with open("alunos.csv", newline="", encoding="utf-8") as arquivo:
    leitor = csv.DictReader(arquivo)
    for aluno in leitor:
        print(aluno["nome"], aluno["nota"])
```
DictReader usa o cabeçalho como chave, facilitando o acesso aos campos.

### Gravar linhas em um CSV
```python
import csv

with open("saida.csv", "w", newline="", encoding="utf-8") as arquivo:
    escritor = csv.writer(arquivo)
    escritor.writerow(["Produto", "Quantidade"])
    escritor.writerow(["Caneta", 10])
    escritor.writerow(["Caderno", 5])
```
O modo w cria ou substitui o arquivo; writerow grava uma linha.

### Acrescentar sem apagar dados existentes
```python
import csv

with open("saida.csv", "a", newline="", encoding="utf-8") as arquivo:
    escritor = csv.writer(arquivo)
    escritor.writerow(["Borracha", 8])
```
O modo a acrescenta novas linhas ao final.
