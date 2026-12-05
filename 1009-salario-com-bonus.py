# beecrowd 1009 - Salário com Bônus
# https://judge.beecrowd.com/pt/problems/view/1009

nome = input()
salario_fixo = float(input())
montante = float(input())

comissao = 15*montante/100
total = comissao + salario_fixo

print(f"TOTAL = R$ {total:.2f}")
