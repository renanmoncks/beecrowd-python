# beecrowd 1040 - Média 3
# https://judge.beecrowd.com/pt/problems/view/1040

n1,n2,n3,n4 = input().split()
n1 = float(n1)
n2 = float(n2)
n3 = float(n3)
n4 = float(n4)
media = ((n1*2) + (n2*3) + (n3*4) + (n4))/(10)
print(f"Media: {media:.1f}")
if media >= 7.0:
    print("Aluno aprovado.")
elif media < 5.0:
    print("Aluno reprovado.")
elif media >= 5.0 and media < 7.0:
    print("Aluno em exame.")
    ne = float(input())
    print(f"Nota do exame: {ne}")
    media_final = ((ne)+(media))/(2)
    if media_final >= 5.0:
        print("Aluno aprovado.")
        print(f"Media final: {media_final:.1f}")
    else:
        print("Aluno reprovado.")
        print(f"Media final: {media_final:.1f}")
