# beecrowd 1019 - Conversão de Tempo
# https://judge.beecrowd.com/pt/problems/view/1019

n = int(input())
horas = n//3600
r1 = n%3600
minutos = r1//60
r2 = r1%60
segundos = r2
print(f"{horas}:{minutos}:{segundos}")
