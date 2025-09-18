import os
os.system ("cls")

distancia = float (input("Qual a distância total da viagem (km)? "))
velocidade_media = float (input("Qual a velocidade média exercida (km/h)? "))
consumo_medio = float (input("Qual o consumo médio do veículo (km/l) "))
preco_litro = float (input("Qual preço do litro de combustível? "))

tempo_estimado = distancia/velocidade_media
print(f"\n O tempo estimado de viagem é: {tempo_estimado} horas\n")

litros = distancia/consumo_medio
print(f"A quantidade total de combustível necessária é: {litros}L \n")

total_litros = litros*preco_litro
print(f"O custo total estimado da viagem é de R${total_litros}\n")