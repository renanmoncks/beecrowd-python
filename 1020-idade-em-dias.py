# beecrowd 1020 - Idade em Dias
# https://judge.beecrowd.com/pt/problems/view/1020

n = int(input())
ano = n//365
r1 = n%365
meses = r1//30
r2 = r1%30
dias = r2

print(f"{ano} ano(s)")
print(f"{meses} mes(es)")
print(f"{dias} dia(s)")
