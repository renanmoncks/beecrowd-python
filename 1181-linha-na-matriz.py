# beecrowd 1181 - Linha na Matriz
# https://judge.beecrowd.com/pt/problems/view/1181

L = int(input())
T = input()

matriz = []
linha = []

for lin in range(12):
    linha = []
    for i in range(12):
        x = float(input())
        linha.append(x)
    matriz.append(linha)
soma = sum(matriz[L])
media = soma/12
if T == 'S':
    print(f"{soma:.1f}")
elif T == 'M':
    print(f"{media:.1f}")
