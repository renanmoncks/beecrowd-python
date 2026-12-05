# beecrowd 1044 - Múltiplos
# https://judge.beecrowd.com/pt/problems/view/1044

a,b = input().split()
a = int(a)
b = int(b)

if a%b==0 or b%a==0:
    print("Sao Multiplos")
else:
    print("Nao sao Multiplos")
