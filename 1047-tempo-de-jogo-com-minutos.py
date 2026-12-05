# beecrowd 1047 - Tempo de Jogo com Minutos
# https://judge.beecrowd.com/pt/problems/view/1047

h,m,hh,mm = map(int, input().split())

if h==hh:
    if m==mm:
        print("O JOGO DUROU 24 HORA(S) E 0 MINUTO(S)")
    elif m>mm:
        print(f"O JOGO DUROU 23 HORA(S) E {(60-m)+mm} MINUTO(S)")
    elif m<mm:
        print(f"O JOGO DUROU 0 HORA(S) E {mm-m} MINUTO(S)")
if h<hh:
    if m==mm:
        print(f"O JOGO DUROU {hh-h} HORA(S) E 0 MINUTO(S)")
    elif m<mm:
        print(f"O JOGO DUROU {hh-h} HORA(S) E {mm-m} MINUTO(S)")
    elif m>mm:
        print(f"O JOGO DUROU {(hh-h)-1} HORA(S) E {(60-m)+mm} MINUTO(S)")
if h>hh:
    if m==mm:
        print(f"O JOGO DUROU {(24-h)+hh} HORA(S) E 0 MINUTO(S)")
    elif m<mm:
        print(f"O JOGO DUROU {(24-h)+hh} HORA(S) E {mm-m} MINUTO(S)")
    elif m>mm:
        print(f"O JOGO DUROU {(23-h)+hh} HORA(S) E {(60-m)+mm} MINUTO(S)")
