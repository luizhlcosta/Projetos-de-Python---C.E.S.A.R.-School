import os
os.system('cls')

level = int(input("Digite o level do voltorb (1 -> 100): "))

if level >= 1 and level <=20:
    print("Potência = ", 20 + level**3,"W")
elif  level >= 21 and level <=40:
    print("Potência = ", 8000 + (level - 10)**2,"W")
elif  level >= 41 and level <=60:
    print("Potência = ", 9000 + level * 5,"W")
elif  level >= 61 and level <=80:
    print("Potência = ", 9300 + level * 2,"W")
elif  level >= 81 and level <=100:
    print("Potência = ", 9500 + level,"W")
else: 
    print("Valor inválido!")