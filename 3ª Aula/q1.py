import os;
os.system ('cls')

altura_min = float(input("Digite a altura mínima permitida: "))
altura_max = float(input("Digite a altura máxima permitida: "))
numero_visitantes = int(input("Digite o número de visitantes interessados em andar na montanha-russa: "))

acesso_negado = 0
acesso_permitido = 0

for i in range (numero_visitantes):
    altura_vis = float(input(f"\nDigite a altura do {i+1}º: "))

    if (altura_vis >= altura_min and altura_vis <= altura_max):
        print("\nAcesso liberado.")
        acesso_permitido += 1
    else:
        print("\nAcesso negado.")
        acesso_negado += 1

print("\n", acesso_permitido, "podem brincar")
print("\n", acesso_negado, "não podem brincar")