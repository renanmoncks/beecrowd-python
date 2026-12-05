# beecrowd 2162 - Picos e Vales
# https://judge.beecrowd.com/pt/problems/view/2162

N = int(input())
lista = list(map(int, input().split()))  
contador = 0

if N == 2:
    if lista[0] != lista[1]:
        print(1)
    else:
        print(0)
    exit()


for i in range(1, N-1):
    if (lista[i] < lista[i+1] and lista[i] < lista[i-1]) or (lista[i] > lista[i+1] and lista[i] > lista[i-1]):
        contador += 1
        if contador == N-2:
            print(1)
    else:
        print(0)
        break
