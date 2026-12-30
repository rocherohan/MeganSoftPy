# import copy
# prices={ "apple": 200, "banana": 50, "orange": 300 }
# sale= copy.copy(prices)
# sale["apple"] = 100
# sale["orange"] = 150
# sale["dragonfruit"] = 300
# print("Original Prices:", prices)
# print("Sale Prices:", sale)
def grade_alone(students):
    return students["grade"]
stu=[{"name": "Alice", "grade": 85}, {"name": "Bob", "grade": 90}, {"name": "Charlie", "grade": 78}]
# print(sorted(stu)) Not possible to sort a list of dictionaries directly without specifying a key
print(sorted(stu, key=lambda x: x["grade"]))  # Sort by grade
print(sorted(stu, key=grade_alone))  # Sort by grade using the function