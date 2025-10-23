def getage():
    while True:
        try:
            age = int(input("Please enter your age: "))
            if age < 0:
                raise ValueError("Age cannot be negative")
            return age  
        except ValueError as ve:
            print("Invalid input:", ve)

age = getage()
print("Your age is:", age)
