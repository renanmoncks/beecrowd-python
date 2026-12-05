# beecrowd 1013 - O Maior
# https://judge.beecrowd.com/pt/problems/view/1013

a,b,c = input().split()
a = int(a)
b = int(b)
c = int(c)

maiorab = (a+b+abs(a-b))/2
if a>b:
    maiorac = (a+c+abs(a-c))/2
    print(f"{maiorac:.0f} eh o maior")
else:
    maiorbc = (b+c+abs(b-c))/2
    print(f"{maiorbc:.0f} eh o maior")
