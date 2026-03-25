while True:
    age = int(input("Enter your age:"))
    Result = age >= 18 and age <= 45
    if Result == False:
        print("Invalid Age")
    else:
        print("Valid Age")
        break

