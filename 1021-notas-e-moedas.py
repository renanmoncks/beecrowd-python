# beecrowd 1021 - Notas e Moedas
# https://judge.beecrowd.com/pt/problems/view/1021

n = float(input())*100
n1 = n//10000
r1 = n%10000
n2 = r1//5000
r2 = r1%5000
n3 = r2//2000
r3 = r2%2000
n4 = r3//1000
r4 = r3%1000
n5 = r4//500
r5 = r4%500
n6 = r5//200
r6 = r5%200
n7 = r6//100
r7 = r6%100
n8 = r7//50
r8 = r7%50
n9 = r8//25
r9 = r8%25
n10 = r9//10
r10 = r9%10
n11 = r10//5
r11 = r10%5
n12 = r11
print("NOTAS:")
print(f"{n1:.0f} nota(s) de R$ 100.00")
print(f"{n2:.0f} nota(s) de R$ 50.00")
print(f"{n3:.0f} nota(s) de R$ 20.00")
print(f"{n4:.0f} nota(s) de R$ 10.00")
print(f"{n5:.0f} nota(s) de R$ 5.00")
print(f"{n6:.0f} nota(s) de R$ 2.00")
print("MOEDAS:")
print(f"{n7:.0f} moeda(s) de R$ 1.00")
print(f"{n8:.0f} moeda(s) de R$ 0.50")
print(f"{n9:.0f} moeda(s) de R$ 0.25")
print(f"{n10:.0f} moeda(s) de R$ 0.10")
print(f"{n11:.0f} moeda(s) de R$ 0.05")
print(f"{n12:.0f} moeda(s) de R$ 0.01")
