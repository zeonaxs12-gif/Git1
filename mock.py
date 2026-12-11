import json

def clean_and_title_text(text: str):
    text=text.strip()
    text=text.title()
    return text

# m=input(">>> ")
# print(clean_and_title_text(m))

def calculate_average_grade(grades: dict):
    natija=sum(grades.values())/len(grades.values())
    return round(natija, 2)

# print(calculate_average_grade({"Matematika": 85, "Fizika": 90, "Tarix": 78}))

def remove_duplicates(items: list):
    a=set(items)
    list(a)
    return a

# print(remove_duplicates(["olma", "banan", "olma", "anor", "banan"]))
# print(remove_duplicates([1, 2, 2, 3, 1, 4])) 

with open("nma.json") as ptr:
    data=json.load(ptr)

min_salary=int(input(">>> "))
for shaxs in data:
    if shaxs['is_active']==1 and shaxs['salary']>min_salary:
        print(f"{shaxs['full_name']} - {shaxs['salary']}\n")