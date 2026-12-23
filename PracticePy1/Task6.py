
emp_idlst = [{"emp_id": 101, "emp_name": "John", "age": 25},{"emp_id": 102, "emp_name": "Jane", "age": 30}, {"emp_id": 103, "emp_name": "Mike", "age": 35}]
print(emp_idlst[0].keys())
print(emp_idlst[0].values())
print(emp_idlst[0].items())
print(emp_idlst[0].get("name"))

emp_idlst[0].update({"age": 22})
print(emp_idlst[0])

emp_idlst[0].pop("age")
print(emp_idlst[0])


a=10
b=9
print(abs(-25))
print(pow(2, 3))
print(round(12.567, 2))
print(float(10))