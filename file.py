# ptr=open("text.txt", "r")
# data=ptr.read().split("\n")
# dct={}
# for info in data:
#     a=info.split(",")
#     if a[-1] not in data:
#         dct[a[-1]]=1
#         # print(info)
#     else:
#         dct[a[-1]]+=1
# print(dct)

# ptr.close()

# ptr=open("text.txt", "r")
# lst=[]
# data=ptr.read().split("\n")
# for visa in data:
#     a=visa.split(",")
#     if "visa" in a[1]:
#         lst.append(visa)
# lst.sort(key=lambda x: x.split()[-1])
# print(lst)  

# ptr.close()

# ptr=open("text.txt", "r")
# lst=[]
# data=ptr.read().split("\n")
# for visa in data:
#     a=visa.split(",")
#     if "0" and "1" and "2" and "3" and "4" and "5" and "6" and "7" and "8" and "9" and "0" in a[0]:
#         print(f"{a[0]} {a[2]} {a[-2]} {a[-1]}")

# ptr.close()

# ptr = open("text.txt", "r")

# data = ptr.read().split("\n")

# for qator in data:
#     bolak = qator.split(',')
#     for iktalik in bolak[-2].split("-"):
#         if iktalik.isdigit():
#             break
#     else:
#         print(f"{bolak[0]} {bolak[1]}")

# ptr.close()

# ptr=open("text.txt", "r")
# data=ptr.read().split("\n")
# dct={}
# for info in data:
#     a=info.split(",")
#     if a[-1] not in dct:
#         dct[a[-1]]=1
#         # print(info)
#     else:
#         dct[a[-1]]+=1
# print(dct)


