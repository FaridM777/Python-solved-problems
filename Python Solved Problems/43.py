Totalseconds = int(input("Enter the Number Of seconds:"))

SecondsPerDay = 60 * 60 * 24 
SecondsPerHour = 60 * 60
SecondsPerMinute = 60

NumberOfDays = Totalseconds // SecondsPerDay
Remainder = Totalseconds % SecondsPerDay
NumberOfHours = Remainder // SecondsPerHour
Remainder = Totalseconds % SecondsPerHour
NumberOfMinutes = Remainder // SecondsPerMinute
Remainder = Totalseconds  % SecondsPerMinute
NumberOfSeconds = Remainder

print(str(NumberOfDays) + ":" + str(NumberOfHours) + ":" + str(NumberOfMinutes) + ":" + str(NumberOfSeconds) )