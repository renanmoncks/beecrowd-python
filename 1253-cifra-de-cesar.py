# beecrowd 1253 - Cifra de César
# https://judge.beecrowd.com/pt/problems/view/1253

N = int(input())

for _ in range(N):
    string = input()
    x = int(input())   

    txt = ""
    for e in string:
        nova = chr((ord(e) - ord('A') - x) % 26 + ord('A'))
        txt += nova
    print(txt)
