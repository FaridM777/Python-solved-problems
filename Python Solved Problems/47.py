LoanAmount = int(input("Enter loan amount:"))
MonthlyPayment = int(input("Enter Monthly payment:"))
TotalMonths = LoanAmount / MonthlyPayment

print("Time Needed To pay the loan is " + str(TotalMonths) + " Months")