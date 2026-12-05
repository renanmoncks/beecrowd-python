# beecrowd 1173 - Preenchimento de Vetor I
# https://judge.beecrowd.com/pt/problems/view/1173

v = int(input())
N = [v]
for i in range(1, 10):
    y = N[i-1]*2
    N.append(y)

for i in range(len(N)):
    print(f"N[{i}] = {N[i]}")
