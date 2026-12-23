# Exercise1 : Personal Information
name = "Roche Rohan"
age = 25
height = 174
salary = 15000.333
is_learningPython = True

print("Name: "+name,type(name))
print("Age: "+str(age),type(age))
print("Height: "+str(height),type(height))
print("Salary: "+str(salary),type(salary))
print("Is Learning Python: "+str(is_learningPython),type(is_learningPython))

# Exercise 2: Basic Calculator
a=20
b=5
print("Addition: ",(a+b))
print("Subtraction: ",(a-b))
print("Multiplication: ",(a*b))
print("Division: ",(a/b))
print("Modulus: ",(a%b))

# Exercise 3: Age Calculator
birth_year = int(input("Enter your birth year: "))
current_year = 2026
age = current_year - birth_year
print("Current Age: ",age)

# Exercise 4: Type Conversion
x="100"
y="200"
z=x+y
print(z,type(z))
p=int(x)+int(y)
print(p,type(p))
