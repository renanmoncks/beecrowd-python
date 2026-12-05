# beecrowd 1183 - Acima da Diagonal Principal
# https://judge.beecrowd.com/pt/problems/view/1183

letra = input()
matriz = []
for lin in range(12):
    linha = []
    for j in range(12):
        x = float(input())
        linha.append(x)
    matriz.append(linha)
soma = 0
for i in range(12):
    for j in range(12):
        if j > i:
            soma += matriz[i][j]

if letra == 'S':
    print(f"{soma:.1f}")
else:
    print(f"{soma/66:.1f}")
