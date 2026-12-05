# beecrowd 1046 - Tempo de Jogo
# https://judge.beecrowd.com/pt/problems/view/1046

a,b = map(int, input().split())

if b>a:
    duracao = b - a
else:
    duracao = (24-a)+b

print(f"O JOGO DUROU {duracao} HORA(S)")
