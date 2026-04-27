import csv

total_vendas = 0
produtos = {}

with open("dados.csv", newline="", encoding="utf-8") as arquivo:
    leitor = csv.DictReader(arquivo)

    for linha in leitor:
        produto = linha["produto"]
        quantidade = int(linha["quantidade"])
        preco = float(linha["preco"])

        total = quantidade * preco
        total_vendas += total

        if produto in produtos:
            produtos[produto] += total
        else:
            produtos[produto] = total

print("=== RELATÓRIO DE VENDAS ===")
print(f"Total vendido: R$ {total_vendas:.2f}\n")

print("Vendas por produto:")
for produto, valor in produtos.items():
    print(f"{produto}: R$ {valor:.2f}")

mais_vendido = max(produtos, key=produtos.get)
print(f"\nProduto com maior faturamento: {mais_vendido}")
