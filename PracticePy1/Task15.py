marks = [85, 90, 78, 92, 88]

total = 0

for mark in marks:
    total += mark

print("Total Marks:", total)
print("Average:", total / len(marks))

# itms=["Pen", "Pencil", "Eraser", "Notebook"]
# print(sum(itms))

for score in [20,80,30,50]:
    if score >= 80:
        print("Grade A")
    elif score >= 50:
        print("Grade B")
    elif score >= 30:
        print("Grade C")
    else:
        print("Grade F")

#list comprehension for the above code
scores=[20, 80, 30, 50]
grades = ["Grade A" if score >= 80 else "Grade B" if score >= 50 else "Grade C" if score >= 30 else "Grade F" for score in scores]
print(grades)
