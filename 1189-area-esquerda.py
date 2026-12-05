# beecrowd 1189 - Área Esquerda
# https://judge.beecrowd.com/pt/problems/view/1189

letra = input()
matriz = []
for i in range(12):
    linha = []
    for j in range(12):
        x = float(input())
        linha.append(x)
    matriz.append(linha)

soma = 0
v = 0
for i in range(12):
    for j in range(12):
        if i + j < 2*i and i + j < 11:
            soma += matriz[i][j]
            v += 1

if letra == "S":
    print(f"{soma:.1f}")
elif letra == "M":
    print(f"{soma/v:.1f}")
