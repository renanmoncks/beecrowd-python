# beecrowd 1036 - Fórmula de Bhaskara
# https://judge.beecrowd.com/pt/problems/view/1036

a,b,c = input().split()
a = float(a)
b = float(b)
c = float(c)
d = b**2 - 4*a*c

if a == 0 or d<0:
    print("Impossivel calcular")
else:
    r1 = (-b + (d**0.5))/(2*a)
    r2 = (-b - (d**0.5))/(2*a)
    print(f"R1 = {r1:.5f}")
    print(f"R2 = {r2:.5f}")
