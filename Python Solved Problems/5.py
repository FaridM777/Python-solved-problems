Age = int(input("Enter your age:"))
HasDrivingLicence = str(input("Do you have a driving license?(Yes/No)"))
HasRecommendations = str(input("Do you have Recommendations?(Yes/No)"))
Result = ((Age >= 21) and (HasDrivingLicence == "Yes")) or (HasRecommendations == "Yes")
if Result == True:
    print("Hired!")
else:
    print("Rejected")
