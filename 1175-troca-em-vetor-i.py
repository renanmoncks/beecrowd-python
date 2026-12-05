# beecrowd 1175 - Troca em Vetor I
# https://judge.beecrowd.com/pt/problems/view/1175

N = []
for i in range(20):
    y = int(input())
    N.append(y)

N.reverse()
for i in range(len(N)):
    print(f"N[{i}] = {N[i]}")
