import os
os.system ('cls')

n1 = int (input("Digite o primeiro número: "))
n2 = int (input("Digite o segundo número: "))

soma = n1 + n2

if soma == 0:
    print("'Cheia de Manias', tome 6 litrão")
elif soma == 1:
    print("'Me leva junto com você', tome uma PITU")
elif soma == 2:
    print("'É tarde demais', 4 longnecks basta")
elif soma == 3:
    print("'Quando te encontrei', 6 longnecks!")
elif soma == 4:
    print("'Deus me livre', manda um Dreher!")
elif soma == 5:
    print("'Cíume de você', desce um engradado!")
elif soma == 6:
    print("'É tarde demais', manda a que tiver gelada!")
else: 
    print("Ta achando que a jukebox é infinita é? Só vale soma de '0' a '6'")