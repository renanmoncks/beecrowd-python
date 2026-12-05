# beecrowd 1060 - Números Positivos
# https://judge.beecrowd.com/pt/problems/view/1060

contador = 0
for i in range(6):
    n = float(input())
    if n >=0:
        contador+= 1

print(f"{contador} valores positivos")
