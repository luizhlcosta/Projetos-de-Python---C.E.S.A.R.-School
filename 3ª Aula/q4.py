import os; os.system ('cls')

print("---------------------URNA ELETRÔNICA---------------------\n")

print("1 - Candidato Harry Potter\n")
print("2 - Candidata Hermione Granger\n")
print("3 - Branco\n")
print("4 - Encerrar\n")

harry_potter = 0
hermione_granger = 0
branco = 0
encerrar = 0

while True:
    voto = int(input("Insira seu voto: "))

    if voto == 1:
        harry_potter += 1
    elif voto == 2: 
        hermione_granger += 1
    elif voto == 3:
        branco += 1
    elif voto == 4:
        print("Encerrando")
        break
    else:
        print("Opção inválida")

print("\n---------------------CONTAGEM DE VOTOS---------------------\n")

print("Votos em Harry Potter: ", harry_potter, "\n")
print("Votos em Hermione Granger: ", hermione_granger, "\n")
print("Votos em branco: ", branco, "\n")