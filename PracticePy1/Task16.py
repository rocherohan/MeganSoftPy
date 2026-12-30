# Global Scope
company_name = "Tech Solutions"

def employee_details():

    # Enclosing Scope
    department = "IT"

    def calculate_salary():

        # Local Scope
        employee_name = "John"
        basic_salary = 30000
        bonus = 5000

        total_salary = sum([basic_salary, bonus])

        print("Company:", company_name)       # Global
        print("Department:", department)       # Enclosing
        print("Employee:", employee_name)      # Local
        print("Basic Salary:", basic_salary)   # Local
        print("Bonus:", bonus)                 # Local
        print("Total Salary:", total_salary)
        print("Name Length:", len(employee_name))  # Built-in

    calculate_salary()

employee_details()