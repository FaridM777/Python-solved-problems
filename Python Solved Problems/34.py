TotalSales = int(input("Enter the TotalSales:"))
percentage = 0
if TotalSales == 1000000:
     percentage = 0.01
elif TotalSales >= 500000 and TotalSales < 1000000:
     percentage = 0.02
elif TotalSales >= 100000 and TotalSales < 500000:
     percentage = 0.03
elif TotalSales >= 50000 and TotalSales < 100000:
     percentage = 0.05
else:
     percentage = 0

commission = percentage * TotalSales
print(commission)
