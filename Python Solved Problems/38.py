Number = int(input("Enter a number:"))
while Number <= 0:
    Number = int(input("Enter a number:"))
    if Number < 0:
       print("Number must be > 0")
counter = 2
while True:
  if Number <= 2:
    print("Prime")
    break
  elif Number % counter == 0:
    print("Not Prime")
    break
  elif counter == Number - 1:
    print("Prime")
    break
  elif counter <= Number / 2:
    counter = counter + 1
    


