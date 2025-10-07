userYear=int(input("Enter the year:"))

if((userYear%4==0 and userYear%100!=0) or (userYear%400==0)):
    print("Given year is leap year")

else:
    print("Not a leap year")    