# Programa: ler valores e calcular média, maior e menor
valores = []
for i in range(5):
    valor = float(input(f"Digite o {i + 1}º valor: "))
    valores.append(valor)
print("Valores:", valores)
print("Média:", sum(valores) / len(valores))
print("Maior:", max(valores))
print("Menor:", min(valores))
