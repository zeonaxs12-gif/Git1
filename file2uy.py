import json

with open("Users.json", "r") as file:
    data = json.load(file)

    # 1

# max_sum = 0
# max_name = ""
# for order in data:
#     jami = 0
#     for item in order['items']:
#         jami += item['price'] * item['quantity']
#     print(order['customer_name'], "-", jami, "$")
#     if jami > max_sum:
#         max_sum = jami
#         max_name = order['customer_name']
# print("\nEng katta buyurtma:")
# print(max_name, "-", max_sum, "$")

    # 2

# eng_arzon = data[0]
# eng_qimmat = data[0]
# print("Barcha menyu:")
# for taom in data:
#     print(taom["name"], "-", taom["price"], "so'm")
#     if taom["category"] == "Pizza":
#         print("Pizza:", taom["name"], "-", taom["price"])
#     if taom["price"] < eng_arzon["price"]:
#         eng_arzon = taom
#     if taom["price"] > eng_qimmat["price"]:
#         eng_qimmat = taom
# print("Eng arzon taom:")
# print(eng_arzon["name"], "-", eng_arzon["price"])
# print("Eng qimmat taom:")
# print(eng_qimmat["name"], "-", eng_qimmat["price"])

    # 3

# eng_arzon = data[0]
# eng_qimmat = data[0]
# jami = 0
# for flight in data:
#     if flight["from"] == "Tashkent":
#         print(flight["flight"], "-", flight["to"], "-", flight["price"], "$")
#     if flight["price"] < eng_arzon["price"]:
#         eng_arzon = flight
#     if flight["price"] > eng_qimmat["price"]:
#         eng_qimmat = flight
#     jami += flight["seats"]
# print("Eng arzon reys:", eng_arzon["flight"], eng_arzon["price"])
# print("Eng qimmat reys:", eng_qimmat["flight"], eng_qimmat["price"])
# print("Jami o'rinlar:", jami)

    # 4

# eng_issiq = data[0]
# eng_sovuq = data[0]
# jami = 0
# for city in data:
#     print(city["city"], "-", city["temperature"], "Gradus")
#     if city["temperature"] > eng_issiq["temperature"]:
#         eng_issiq = city
#     if city["temperature"] < eng_sovuq["temperature"]:
#         eng_sovuq = city
#     jami += city["temperature"]
# ortacha = jami / len(data)
# print("Eng issiq shahar:", eng_issiq["city"])
# print("Eng sovuq shahar:", eng_sovuq["city"])
# print("O'rtacha harorat:", round(ortacha, 2), "Gradus")