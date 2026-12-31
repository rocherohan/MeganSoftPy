empl_lst = {
    101: "Roche",
    102: "Rohan",
    103: "Shiva",
    104: "Pradeep"
}

def check_access(og_func):
    def wrapper(emp_id):
        if emp_id in empl_lst:
            print(f" Access Granted! Welcome {empl_lst[emp_id]}")
            og_func(emp_id)
        else:
            print(" Access Denied :( ")
    return wrapper

@check_access
def office_entry(emp_id):
    print(f"Employee ID {emp_id} entered the office")


# Employees tapping their ID cards
office_entry(101)
office_entry(105)
office_entry(103)


# def greet():
#     print("Hello, team!")
#
# # The wrapper (decorator)
# def add_banner(original_func):
#     def wrapper():
#         print("***** START *****")
#         original_func()          # Runs greet()
#         print("***** END *****")
#     return wrapper
#
# # Manually wrap greet
# greet = add_banner(greet)
# greet()