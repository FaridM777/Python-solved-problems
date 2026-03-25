Pennies = int(input("Enter the amount of Pennies:"))
Nickels = int(input("Enter the amount of Nickels:"))
Dimes = int(input("Enter the amount of Dimes:"))
Qaurters = int(input("Enter the amount of Qaurters:"))
Dollars = int(input("Enter the amount of Dollars:"))

TotalPennies = Pennies*1 + Nickels*5 + Dimes*10 + Qaurters*25 + Dollars*100
TottalDollars = TotalPennies/100

print (TotalPennies)
print (TottalDollars)