# beecrowd 1180 - Menor e Posição
# https://judge.beecrowd.com/pt/problems/view/1180

N = int(input())
lista = list(map(int, input().split()))
menor = min(lista)
pos = lista.index(menor)
print(f"Menor valor: {menor}")
print(f"Posicao: {pos}")
