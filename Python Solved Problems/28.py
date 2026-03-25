N = int(input("Enter a Number:"))
counter = 0
sum = 0

while counter <= N:
    counter += 1
    if counter % 2 != 0:
     sum = sum + counter
    if N == counter:
     print(sum)


    