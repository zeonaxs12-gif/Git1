import json 

with open("Users.json") as ptr:
    data=json.load(ptr)

# for mahsulot in data:
#     a=mahsulot['narx']*mahsulot['son']
#     print(f"{mahsulot['nom']} - {a}")

# eng_katta = max(data, key=lambda x: x["aholi"])
# print(eng_katta)

# for pro in data:
#     if 1000>pro['price']>500 and pro['is_available']==1:
#         print(f"{pro['id']} - {pro['material']}")

# a=input("Material nomi: ")
# b=[]
# for pro in data:
#     if pro['material']==a and pro['is_available']==1:
#         b.append(pro)
#         b=sorted(b, key=lambda x: x['price'])
#         print(b)

# for pro in data:
#     if pro['is_available']==0 and pro['price']<1000:
#         print(f"{pro['material']}")

# dct={}
# for shaxs in data["orders"]:
#     if shaxs['customer'] not in dct:
#         dct[shaxs['customer']]=shaxs['amount']
#     else:
#         dct[shaxs['customer']]+=shaxs['amount']

# print(dct)

# dct = {}
# for orta in data['courses']:
#     baholar = data['courses'][orta]
#     jami = 0
#     for oquvchi in baholar:
#         jami += oquvchi['grade']
#     a = jami / len(baholar)
#     dct[orta] = a
# print(dct)

# a=max(data['products'], key=lambda x: x['price'])
# print(f"{a['name']} - {a['price']}")

# dct={}
# for shaxs in data["sales"]:
#     if shaxs['month'] not in dct:
#         dct[shaxs['month']]=shaxs['amount']
#     else:
#         dct[shaxs['month']]+=shaxs['amount']

# print(dct)

