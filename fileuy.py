ptr=open("text.txt")
data=ptr.read().split("\n")
dct={}
for info in data:
    a=info.split(",")
    if a[-4] not in dct:
        dct[a[-4]]=1
    else:
        dct[a[-4]]+=1
brend = max(dct, key=dct.get)
print(brend)

davlatlar = {}

for info in data:
    a = info.split(",")

    if a[-4] == brend:
        if a[-1] not in davlatlar:
            davlatlar[a[-1]] = 1
        else:
            davlatlar[a[-1]] += 1

eng_kop = max(davlatlar, key=davlatlar.get)
eng_kam = min(davlatlar, key=davlatlar.get)

print(eng_kop, davlatlar[eng_kop])
print(eng_kam, davlatlar[eng_kam])

ptr.close()