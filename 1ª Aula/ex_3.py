import os
os.system ("cls")

quantidade_cigarros = int(input("Quantos cigarros você fuma por dia? "))
anos = int(input("A quantos anos você fuma? "))

total_cigarros = quantidade_cigarros*(anos*365) 

tempo_perdido = total_cigarros * 10
tempo_dias = tempo_perdido/1440

print(f"\nO fumante já perdeu {tempo_dias:.0f} dias de vida.")
