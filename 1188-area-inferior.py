# beecrowd 1188 - Área Inferior
# https://judge.beecrowd.com/pt/problems/view/1188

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
        if i + j > 11 and i + j < 2*i:
            soma += matriz[i][j]
            v += 1

if letra == "S":
    print(f"{soma:.1f}")
elif letra == "M":
    print(f"{soma/v:.1f}")
