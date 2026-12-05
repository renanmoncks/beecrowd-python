# beecrowd 1028 - Figurinhas
# https://judge.beecrowd.com/pt/problems/view/1028

def mdc(a, b):
    while b != 0:
        a, b = b, a%b
    return a

N = int(input())
for i in range(N):
    x,y = map(int, input().split())
    print(f"{mdc(x, y)}")
