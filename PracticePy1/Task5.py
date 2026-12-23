# Integer Functions
print("Integer Functions:")
num = 25

print(abs(num))
print(pow(num, 2))
print(max(10, 20, 30))
print(min(10, 20, 30))
print(sum([10, 20, 30]))
print(divmod(num, 4))
print(bin(num))
print(oct(num))
print(hex(num))
print(float(num))
print(str(num))
print(num.bit_length())
print(num.bit_count())

# Float Functions
print("\nFloat Functions:")
num = 25.6789

print(round(num))
print(round(num, 2))
print(abs(num))
print(int(num))
print(float(num))
print(max(10.5, 20.5, 30.5))
print(min(10.5, 20.5, 30.5))
print(sum([10.5, 20.5, 30.5]))
print(num.is_integer())
print(num.as_integer_ratio())
print(num.hex())

# String functions
print("\nString Functions:")
name = "python programming"

print(name.upper())
print(name.lower())
print(name.title())
print(name.capitalize())
print(name.replace("python", "java"))
print(name.split())
print(len(name))

# List Functions
print("\nList Functions:")
numbers = [1, 2, 3, 4, 5]
print(sum(numbers))
print(max(numbers))
print(min(numbers))
print(sorted(numbers))