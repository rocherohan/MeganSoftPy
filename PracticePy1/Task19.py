employees = {
    "Arun": {"salary": 40000, "rating": 5},
    "Priya": {"salary": 50000, "rating": 3},
    "Rahul": {"salary": 35000, "rating": 4},
    "Divya": {"salary": 45000, "rating": 2}
}

bonuses = {
    name: details["salary"] * 0.15
    for name, details in employees.items()
    if details["rating"] >= 4
}

print("Employee Bonuses:", bonuses)