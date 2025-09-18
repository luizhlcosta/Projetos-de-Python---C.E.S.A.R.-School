import os
os.system ('cls')

ano_adm = int(input("Digite o ano de admissão: "))
ano_reajuste = int(input("Digite o ano do último ajuste salarial: "))
salario_atual = float(input("Digite seu salário atual: "))

if ano_reajuste - ano_adm >= 2:
    if 2025 - ano_adm > 10:
        print("Salário reajustado = R$", salario_atual*1.3)
    elif 2025 - ano_adm >= 5 and ano_adm <= 10:
        print("Salário reajustado = R$", salario_atual*1.2)
    elif 2025 - ano_adm < 5:
        print("Salário reajustado = R$", salario_atual*1.1)
else:
    print("Reajuste não aprovado")