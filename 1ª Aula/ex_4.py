import os
os.system ("cls")

numero_carros = int(input("Quantidade de carros vendidos: "))
valor_total = float(input("Valor total das vendas: "))
salario_fixo = float(input("Salário do vendedor: "))
comissao_fixa = float(input("Comissão fixa do vendedor: "))

salario_final = salario_fixo + (comissao_fixa * numero_carros) + (valor_total * 0.05)

print (f"O salário final do vendedor será de R$ {salario_final:.2f}")