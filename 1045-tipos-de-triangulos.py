# beecrowd 1045 - Tipos de Triângulos
# https://judge.beecrowd.com/pt/problems/view/1045

A,B,C = input().split()
A = float(A)
B = float(B)
C = float(C)

if C > B:
    B, C = C, B
if C > A:
    C, A = A, C
if B > A:
    B, A = A, B

if A>=B+C:
    print("NAO FORMA TRIANGULO")
elif A**2 == B**2 + C**2:
    print("TRIANGULO RETANGULO")
elif A**2 > B**2 + C**2:
    print("TRIANGULO OBTUSANGULO")
elif A**2 < B**2 + C**2:
    print("TRIANGULO ACUTANGULO")
    
if A==B==C:
    print("TRIANGULO EQUILATERO")
elif A==B and B!=C:
    print("TRIANGULO ISOSCELES")
elif A==C and C!=B:
    print("TRIANGULO ISOSCELES")
elif B==C and B!=A:
    print("TRIANGULO ISOSCELES")
