# beecrowd 1018 - Cédulas
# https://judge.beecrowd.com/pt/problems/view/1018

n = int(input())
n1 = n//100 
r1 = n%100 
n2 = r1//50 
r2 = r1%50 
n3 = r2//20 
r3 = r2%20 
n4 = r3//10 
r4 = r3%10 
n5 = r4//5 
r5 = r4%5 
n6 = r5//2 
r6 = r5%2 
n7 = r6//1
print(n)
print(f"{n1} nota(s) de R$ 100,00")
print(f"{n2} nota(s) de R$ 50,00")
print(f"{n3} nota(s) de R$ 20,00")
print(f"{n4} nota(s) de R$ 10,00")
print(f"{n5} nota(s) de R$ 5,00")
print(f"{n6} nota(s) de R$ 2,00")
print(f"{n7} nota(s) de R$ 1,00")
