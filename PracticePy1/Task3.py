# With Returntype
def user_information(skill,user_skill=[]):
    user_skill.append(skill)
    # user_skill=skill
    return user_skill,"Developer",1
print("Roche :",user_information(222))
print("Rohan :",user_information(True))
print("Rahul :",user_information("Java"))
print("\n")
# No Returntype
def user_info(skill,user_skill=[]):
    user_skill.append(skill)
    # user_skill=skill

print("Sam :",user_info(222))