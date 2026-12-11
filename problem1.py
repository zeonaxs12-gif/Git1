def find_top_three_numbers_sorted(data: list) -> list:
    """Har bir tuple ichidan eng katta 3 ta sonni kamayish tartibida qaytaradi."""
    result = []
    for item in data:
        sorted_item = sorted(item, reverse=True)
        top_three = tuple(sorted_item[:3])
        result.append(top_three)
    return result


if __name__ == "__main__":
    assert find_top_three_numbers_sorted([(10, 20, 30, 11), (5, 15), (40,), (7, 8, 50, 3)]) == [
        (30, 20, 11),
        (15, 5),
        (40,),
        (50, 8, 7),
    ]
    assert find_top_three_numbers_sorted([]) == []
    assert find_top_three_numbers_sorted([(5,), (12, 3), (0, -1)]) == [(5,), (12, 3), (0, -1)]
    assert find_top_three_numbers_sorted([(4, 4, 4, 4), (2, 2, 2), (10, 10, 10, 10)]) == [
        (4, 4, 4),
        (2, 2, 2),
        (10, 10, 10),
    ]
    assert find_top_three_numbers_sorted([(-10, -5, -20, -1), (-3, -2, -1), (-50, -100)]) == [
        (-1, -5, -10),
        (-1, -2, -3),
        (-50, -100),
    ]
    print(find_top_three_numbers_sorted([(10, 20, 30, 11), (5, 15), (40,), (7, 8, 50, 3)]))
