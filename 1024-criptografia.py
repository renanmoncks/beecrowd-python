# beecrowd 1024 - Criptografia
# https://judge.beecrowd.com/pt/problems/view/1024

N = int(input())

for _ in range(N):
    string = input()
    
    
    string_ = ""
    for s in string:
        if s.isalpha():
            string_ += chr(ord(s) + 3)
        else:
            string_ += s
    
   
    string_ = string_[::-1]
    
    
    stri = ""
    metade = len(string_) // 2
    for i in range(len(string_)):
        if i >= metade:
            stri += chr(ord(string_[i]) - 1)
        else:
            stri += string_[i]
    
    print(stri)
