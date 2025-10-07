# Q1. Age Group Categorization
# Classify a person’s age group:
# ->Child (< 13)
# ->Teenager (13–19)
# ->Adult (20–59)
# ->Senior (60+)

userAge=int(input("Enter your age:"))
if(userAge<=0):
    print("Invalid age:")
elif(userAge<13):
    print("Child")
elif(userAge<=19):
    print("Teenager")
elif(userAge<=59):
    print("Adult")
else:
    print("Senior")
