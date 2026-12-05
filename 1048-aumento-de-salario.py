# beecrowd 1048 - Aumento de Salário
# https://judge.beecrowd.com/pt/problems/view/1048

s = float(input())
if s<= 400:
    print(f"Novo salario: {s + ((15*s)/(100)):.2f}")
    print(f"Reajuste ganho: {(15*s)/(100):.2f}")
    print("Em percentual: 15 %")
elif s> 400 and s<=800:
    print(f"Novo salario: {s + ((12*s)/(100)):.2f}")
    print(f"Reajuste ganho: {(12*s)/(100):.2f}")
    print("Em percentual: 12 %")
elif s>800 and s<=1200:
    print(f"Novo salario: {s + ((10*s)/(100)):.2f}")
    print(f"Reajuste ganho: {(10*s)/(100):.2f}")
    print("Em percentual: 10 %")
elif s>1200 and s<=2000:
    print(f"Novo salario: {s + ((7*s)/(100)):.2f}")
    print(f"Reajuste ganho: {(7*s)/(100):.2f}")
    print("Em percentual: 7 %")
elif s>2000:
    print(f"Novo salario: {s + ((4*s)/(100)):.2f}")
    print(f"Reajuste ganho: {(4*s)/(100):.2f}")
    print("Em percentual: 4 %")
