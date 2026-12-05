# beecrowd 1174 - Seleçao em Vetor I
# https://judge.beecrowd.com/pt/problems/view/1174

A = []
for i in range(100):
    x = float(input())
    A.append(x)
    if x <= 10:
        print(f"A[{i}] = {A[i]:.1f}")
