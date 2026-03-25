while True:
  N = int(input("Enter a Number:"))
  if N <= 0:
      print("factorail must be a positive number.")
  else:
     break
counter = N + 1
Factorail = 1
while counter != 1:
   counter -= 1
   Factorail = Factorail * counter
   if counter == 1:
      print(Factorail)
