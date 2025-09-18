import os
os.system('cls')

banho = 0, tosa = 0, banho_tosa = 0, outros = 0, i = 1

for i in range (5):
    int(input("Digite o serviço desejado: "))

    if (i == 1):
        banho += 1
    elif (i == 2):
        tosa += 1
    elif (i == 3):
        banho_tosa += 1
    elif (i == 4):
        outros += 1

print("Banho = ", banho)
print("Tosa = ", tosa)
print("Banho e tosa = ", banho_tosa)
print("Outros = ", outros)