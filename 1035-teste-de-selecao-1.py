# beecrowd 1035 - Teste de Seleção 1
# https://judge.beecrowd.com/pt/problems/view/1035

a,b,c,d = input().split()
a = int(a)
b = int(b)
c = int(c)
d = int(d)

if b>c and d>a and c+d>a+b and c>0 and d>0 and a%2 == 0:
    print("Valores aceitos")
else:
    print("Valores nao aceitos")
