# beecrowd 1168 - LED
# https://judge.beecrowd.com/pt/problems/view/1168

leds = {"0": 6, "1": 2, "2": 5, "3": 5, "4": 4, "5": 5, "6": 6, "7": 3, "8": 7, "9": 6}
N = int(input())
for i in range(N):
    x = input()
    total = 0
    for s in x:
        total += leds[s]
    print(f"{total} leds")
