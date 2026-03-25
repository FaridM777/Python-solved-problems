n1 = int(input("Enter the first number:"))
n2 = int(input("Enter the second number:"))
n3 = int(input("Enter the Third number:"))

if n1 - n2 >= 0:
 if n1 - n3 >= 0:
  max = n1
  print(max)
 else:
  max = n3
  print(n3)
elif n2 - n3 >= 0:
 max = n2
 print(max)
else:
 max = n3
 print(max)