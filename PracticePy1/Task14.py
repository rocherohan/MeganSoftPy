i = 1

while i <= 5:
    print(i)
    i += 1

count = 5

while count > 0:
    print(count)
    count -= 1

print("Time Up")

balance = 5000

while balance > 0:

    withdraw = int(input("Enter withdrawal amount: "))

    if withdraw <= 0:
        print("Enter a positive amount.")

    elif withdraw <= balance:
        balance -= withdraw
        print("Remaining Balance:", balance)

    else:
        print("Insufficient Balance")

print("Account balance is zero")