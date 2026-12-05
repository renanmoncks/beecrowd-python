# beecrowd 1182 - Coluna na Matriz
# https://judge.beecrowd.com/pt/problems/view/1182

C = int(input())
T = input()

matriz = []
linha = []

for lin in range(12):
    linha = []
    for i in range(12):
        x = float(input())
        linha.append(x)
    matriz.append(linha)
coluna = C
soma = sum(lin[coluna] for lin in matriz)
media = soma/12
if T == 'S':
    print(f"{soma:.1f}")
elif T == 'M':
    print(f"{media:.1f}")
