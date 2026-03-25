TaskDurationInDays = int(input("Enter the number of Days:"))
TaskDurationInHours = int(input("Enter the number of Hours:"))
TaskDurationInMinutes = int(input("Enter the number of Minutes:"))
TaskDurationInSeconds = int(input("Enter the number of Seconds:"))

SecondsPerDay = 60 * 60 * 24 
SecondsPerHour = 60 * 60
SecondsPerMinute = 60

TotalDurationInSeconds = (SecondsPerDay*TaskDurationInDays) + (SecondsPerHour*TaskDurationInHours) + (SecondsPerMinute*TaskDurationInMinutes) + TaskDurationInSeconds

print(TotalDurationInSeconds)
