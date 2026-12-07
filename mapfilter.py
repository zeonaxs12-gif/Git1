    # 1

# def Yil(a):
#     b=["Yanvar","Fevra","Mart","Aprel","May","Iyun","Iyul","Avgust","Sentabr","Oktabr","Noyabr","Dekabr"]
#     natija=(f"{a[:3:]}{b[(int(a[3])*10+int(a[4]))-1]}{a[5::]}")
#     print(natija)

# a=str(input("Kun.Oy.Yil = "))
# Yil(a)

    # 2

# date=[
#     ("user1" ,50),
#     ("user2",60),
#     ("user1",40),
#     ("user3",30)
# ]

# dct={}
# for i in date:
#     if i[0] not in dct:
#         dct[i[0]]=i[1]
#     else:
#         dct[i[0]]+=i[1]
        
# print(max(dct, key=dct.get))

    # 3

# def ortacha_ballari(ballar: dict) -> dict:
#     natija = {}
#     for sinf, baholar in ballar.items():
#         if len(baholar) == 0:
#             natija[sinf] = 0
#         else:
#             ortacha = sum(baholar) / len(baholar)
#             natija[sinf] = int(ortacha + 0.5)
#     return natija

# ballar = {
#     "Class B": [96, 76, 98],
#     "Class C": [60, 90]
# }
# print(ortacha_ballari(ballar))
