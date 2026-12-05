# beecrowd 1038 - Lanche
# https://judge.beecrowd.com/pt/problems/view/1038

c,q = input().split()
c = int(c)
q = int(q)

if c==1:
    p=4
elif c==2:
    p=4.50
elif c==3:
    p=5
elif c==4:
    p=2
elif c==5:
    p=1.50
preco = p*q    


print(f"Total: R$ {preco:.2f}")
