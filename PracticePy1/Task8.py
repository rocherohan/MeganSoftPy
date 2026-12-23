



# String slicing
text = "ProgrammingSkills"
print(text[0:11])
print(text[11:])
print(text[::-1])

# List slicing
numbers = [5, 15, 25, 35, 45, 55, 65, 75]

print(numbers[1:5])
print(numbers[::2])
print(numbers[-3:])

# Tuple slicing
fruits = ("Apple", "Banana", "Mango", "Orange", "Grapes", "Guava", "Papaya")
first_fruits = fruits[:4]
last_fruits = fruits[4:]

print("First Fruits:", first_fruits)
print("Last Fruits:", last_fruits)

days=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30]
#slicing to exclude weekends (assuming weekends are 6 and 7)
weekdays = days[0:5] + days[7:12] + days[14:19] + days[21:26] + days[28:30]
print("Weekdays:", weekdays)