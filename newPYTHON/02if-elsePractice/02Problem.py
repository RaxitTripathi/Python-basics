# Movie Ticket Pricing
#Problem:Movie ticket are priced based on age:$12 for adults(18 and over)
#$8 for children.Everyone gets a $2 discount on wednesday

print("WELOCOME TO CINEMATIC THREATER WEBSITE")
totalViewer=int(input("Enter total number of viewer-:"))
movieDay=input("Enter day of the week (sun(1), mon(2), tue(3), wed(4), thu(5), fri(6), sat(7)): ")
totalPrice=0

for total in range(totalViewer):
    price=input("Press A for Adult (>=18, $12)\nPress C for Child (<18,1$8): ").upper()
    
    if (price=='A'):
        totalPrice+=12
        if(movieDay=='4'):
            totalPrice-=2

    elif(price=='C'):
        totalPrice+=8
        if(movieDay=='4'):
            totalPrice-=2

    else:
        print("invalid input")

print("Your total ticket price = ",totalPrice)