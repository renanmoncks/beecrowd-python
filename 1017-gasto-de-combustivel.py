# beecrowd 1017 - Gasto de Combustível
# https://judge.beecrowd.com/pt/problems/view/1017

horas = int(input())
vmedia = int(input())

litros = horas*vmedia/12

print(f"{litros:.3f}")
