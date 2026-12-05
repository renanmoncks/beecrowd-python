# beecrowd 1177 - Preenchimento de Vetor II
# https://judge.beecrowd.com/pt/problems/view/1177

T = int(input())
N = []
x = 0
for i in range(1000):
    N.append(x)
    x += 1
    if x == T:
        x = 0
    print(f"N[{i}] = {N[i]}")
