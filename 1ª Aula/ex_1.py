import os
os.system ("cls")

nome = input("Digite o nome do cliente: ")
numeroPedido = int (input("Digite o número do pedido: "))
valor = float (input("Qual o valor da compra? "))
forma_pagamento = input ("Qual será a forma de pagamento? ")

print(f"O cliente {nome} realizou o pedido Nº {numeroPedido} no valor de R$ {valor}, e o seu pagamento será {forma_pagamento}. \n")