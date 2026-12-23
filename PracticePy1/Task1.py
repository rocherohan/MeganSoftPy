birth_year = int(input("Enter your birth year: "))
current_year = 2026
age = current_year - birth_year
print("Current Age: ",age)
#------------------------------------------------>
com=5+8j
print(com,type(com))
print(com.real,type(com.real))
print(com.imag,type(com.imag))
#------------------------------------------------>
d = True
print(d,type(d))
print(d*4,type(d*4)) #Boolean inherits from integer, so we can perform arithmetic
                    # operations on boolean values.
print(isinstance(d,int)==True)
#------------------------------------------------>
name="Praveen"
print(name,type(name))
name="Pravin"
print(name)
print(name[-3],type(name[-3]))
# Here String literals has negative indexing, so
# we can access the characters from the end of the string using negative indexing.

#------------------------------------------------>
lst=[1,False,3,'time',5]
print(lst,type(lst))
lst[0]="ONE"
print(lst)
#------------------------------------------------>
tu = ("one","two","three")
# tu[0]="car" // Tuples are immutable, so we cannot change the value of a tuple
print(tu,type(tu))
#------------------------------------------------>
ra=range(1,10,2)
# ra=range("Fox",10,2) // Range function only accepts integer values, so we cannot pass string values in range function
print(list(ra))
print(ra,type(ra))
#------------------------------------------------>
emp={
    "emp_name": "Rohan",
    "emp_id": 101,
    "emp_salary": 15000.333
}
print(emp,type(emp))
print(emp["emp_name"])
print(emp["emp_id"])
emp["emp_salary"]=20000.555
print(emp)
#------------------------------------------------>
se={2,4,4,1,1,6,3,4,5}
print(se,type(se))
se.add(10)
print(se)
se.remove(6)
print(se)
# se[0]=10
# print(se) // Indexing is not supported in set
#------------------------------------------------>
frose=frozenset({9,8,7,7,6,8})
# frose.add(12) // FrozenSet is immutable, so we cannot add or remove elements
print(frose,type(frose))
#------------------------------------------------>
by1=b"hello"
print(by1,type(by1))
print(by1[0],type(by1[0]))
# by1[0]=76 // Bytes are immutable, so we cannot change the value of a byte
# print(by1) // This will raise an error
#------------------------------------------------>
by2=bytearray(b"world")
print(by2,type(by2))
by2[1]=80
print(by2)
#------------------------------------------------>
# view1 = memoryview(by1)
# view1[0]=76
# print(view1,type(view1))

view2 = memoryview(by2)
print(view2,type(view2))
view2[2]=90
print(view2)

#------------------------------------------------>
empid= None
print(empid,type(empid))

