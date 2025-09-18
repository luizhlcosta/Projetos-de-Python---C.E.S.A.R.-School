import os;
os.system ('cls')

print("----------------VERIFICADOR DE NÚMERO PERFEITO----------------\n\n")

num = int(input("Digite o número: "))
soma = 0

for i in range (1, num):
    if num%i == 0:
        soma += i

if soma == num:
    print("Número é perfeito")
else:
    print("Número não é perfeito")