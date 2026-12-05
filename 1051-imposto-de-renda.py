# beecrowd 1051 - Imposto de Renda
# https://judge.beecrowd.com/pt/problems/view/1051

r = float(input())
if r <= 2000:
    print("Isento")
elif r>2000 and r<=3000:
    imposto = (0.08)*(r-2000)
    print(f"R$ {imposto:.2f}")
elif r>3000 and r<=4500:
    imposto = (0.08)*(1000) + (0.18)*(r-3000)
    print(f"R$ {imposto:.2f}")
else:
    imposto = (0.08)*(1000) + (0.18)*(1500) + (0.28)*(r-4500)
    print(f"R$ {imposto:.2f}")
