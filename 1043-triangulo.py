# beecrowd 1043 - Triângulo
# https://judge.beecrowd.com/pt/problems/view/1043

a,b,c = input().split()
a = float(a)
b = float(b)
c = float(c)
p = a+b+c
area = ((a+b)*c)/(2)
if a<b+c and b<a+c and c<a+b:
    print(f"Perimetro = {p:.1f}")
else:
    print(f"Area = {area:.1f}")
