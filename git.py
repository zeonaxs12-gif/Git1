# import json

# with open("Users.json", "r") as ptr:
#     data=json.load(ptr)

# for branch in data['branches']:
#     print(branch['name'])

# for py in data['branches']:
#     # print(py)
#     for br in py['teachers']:
#         # print(br)
#         if "Python" in br['subject']:
#             # print(py['name'])
#             print(f"{py['name']} - {br['name']} - {br['experience']}")

# for branch in data['branches']:
#         print(f"{branch['name']} - {len(branch['students'])}")

# text='ali  VALIYEV, malika jamolova,, SARDOR sobirov'
# print(text.strip().title())

# text = "Bahor keldi. Bahor go'zal, bahor yoqimli! Qish ketdi."
# list(text)
# dct={}
# for shaxs in text.lower().split():
#     # print(ib)
#     if shaxs not in dct:
#         dct[shaxs]=1
#     else:
#         dct[shaxs]+=1
# print(dct)

lst=['Python', 'java', 'python', 'C', 'JAVA', 'c++', 'C']
a=str(lst)
lstt=[]
for i in a.lower():
    if i not in lstt:
        lstt.append(i)
    else:
        pass
print(lstt)