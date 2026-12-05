# beecrowd 1010 - Cálculo Simples
# https://judge.beecrowd.com/pt/problems/view/1010

a,b,c = input().split()
d,e,f = input().split()
a = int(a)
b = int(b)
c = float(c)
d = int(d)
e = int(e)
f = float(f)

total = (b*c)+(e*f)
print(f"VALOR A PAGAR: R$ {total:.2f}")
