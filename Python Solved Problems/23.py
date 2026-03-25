import math
a = int(input())
b = int(input())
c = int(input())
p = (a+b+c)/2
area = math.pi * ((a*b*c) / (4*math.sqrt(p*(p-a)*(p-b)*(p-c))))**2
print(area)