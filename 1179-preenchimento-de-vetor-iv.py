# beecrowd 1179 - Preenchimento de Vetor IV
# https://judge.beecrowd.com/pt/problems/view/1179

par = []
impar = []
for i in range(15):
    x = int(input())
    if x % 2 == 0:
        par.append(x)
    else:
        impar.append(x)
    if len(par) == 5:
        for j in range(5):
            print(f"par[{j}] = {par[j]}")
        par = []
    if len(impar) == 5:
        for e in range(5):
            print(f"impar[{e}] = {impar[e]}")
        impar = []
for e in range(len(impar)):
    print(f"impar[{e}] = {impar[e]}")
for j in range(len(par)):
    print(f"par[{j}] = {par[j]}")
