a=input("Enter a number: ")
print(a)
for i in range(1,int(a)+1):
    for j in range(i):
        print("*",end=" ")
    print()

print()
print("\n".join(" ".join("*" for _ in range(i)) for i in range(1, int(a) + 1)))
