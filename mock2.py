def count_passing_students(grades: list[int], passingGrade: int):
    count = 0
    for grade in grades:
        if grade >= passingGrade:
            count += 1
    return count

# grades = [45, 60, 75, 30, 90]
# passingGrade = int(input(">>> "))
# print(count_passing_students(grades, passingGrade))

def ends_with_gram(words: list[str]):
    result = []
    for gram in words:
        if gram.endswith("gram"):
            result.append(gram)
    return result

# words = ["telegram", "Instagram", "hello", "program", "diagram", "world"]
# print(ends_with_gram(words))

def find_top_three_numbers_sorted(data: list):
    result = []
    for item in data:
        sorted_item = sorted(item, reverse=True)
        top_three = tuple(sorted_item[:3])
        result.append(top_three)
    return result

# data = [(10, 20, 30, 11), (5, 15), (40,), (7, 8, 50, 3)]
# print(find_top_three_numbers_sorted(data))



