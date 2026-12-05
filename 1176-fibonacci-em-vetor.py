# beecrowd 1176 - Fibonacci em Vetor
# https://judge.beecrowd.com/pt/problems/view/1176

fib = [0,1]
for i in range(2, 61):
    y = (fib[i-1] + fib[i-2])
    fib.append(y)
T = int(input())
for i in range(T):
    N = int(input())
    print(f"Fib({N}) = {fib[N]}")
