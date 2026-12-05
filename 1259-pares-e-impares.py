# beecrowd 1259 - Pares e Ímpares
# https://judge.beecrowd.com/pt/problems/view/1259

N = int(input())
par = []
impar = []
for i in range(N):
    x = int(input())
    if x % 2 == 0:
        par.append(x)
    else:
        impar.append(x)
for e in sorted(par):
    print(e)
impar.sort()
impar.reverse()
for e in impar:
    print(e)
