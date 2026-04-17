valor_produto = float(input("Valor do produto: "))
percentual = float(input("Percentual da comissão (%): "))

comissao = valor_produto * (percentual / 100)

print("Comissão do vendedor:", comissao)