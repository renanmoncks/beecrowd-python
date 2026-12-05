# beecrowd 1858 - A Resposta de Theon
# https://judge.beecrowd.com/pt/problems/view/1858

N = int(input())
x = list(input().split())
minimo = min(x)
indice = x.index(minimo)
print(indice+1)
