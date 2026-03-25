Age = int(input("Enter your age:"))
HasDrivingLicence = str(input("Do you have a driving license?(Yes/No)"))
Result = (Age >= 21) and (HasDrivingLicence == "Yes")
if Result == True:
    print("Hired!")
else:
    print("Rejected!")