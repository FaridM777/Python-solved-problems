n1 = int(input("Enter the first number:"))
n2 = int(input("Enter the second number:"))
if n1 - n2 > 0:
    max = n1
    print(max)
elif n1 - n2 == 0:
    print("The Numbers are eqaul!")
else:
    max = n2
    print(max)
