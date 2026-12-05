# beecrowd 1171 - Frequência de Números
# https://judge.beecrowd.com/pt/problems/view/1171

N = int(input())
valores = []

# lê todos os valores na lista
for _ in range(N):
    valores.append(int(input()))

# pega apenas os valores distintos, já ordenados
unicos = sorted(list(set(valores)))

# conta quantas vezes cada valor aparece
for v in unicos:
    contador = 0
    for x in valores:
        if x == v:
            contador += 1
    print(f"{v} aparece {contador} vez(es)")
