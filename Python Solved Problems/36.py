NumberOne = int(input("Enter the First Number:"))
NumberTwo = int(input("Enter the Second Number:"))
while True:
  OperationType = str(input("Select operation type +,-,/,*:"))
  if OperationType == "+":
      print(NumberOne + NumberTwo)
      break
  elif OperationType == "-":
      print(NumberOne - NumberTwo)
      break
  elif OperationType == "/":
      print(NumberOne / NumberTwo)
      break
  elif OperationType == "*":
      print(NumberOne * NumberTwo)
      break
  else:
      print("Please Enter a valid Operation")
