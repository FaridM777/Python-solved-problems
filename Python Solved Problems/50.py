for i in range (3):
   PINcode = int(input("Enter your PIN:"))
   if PINcode == 1234:
      Balance = 7500
      print("Your Balance is: " + str(Balance))
      break
   else:
       print("Wrong PIN")
else:
   print("Card is Locked")
