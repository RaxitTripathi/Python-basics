# PRINT MULTIPLICATION TABLE UPTO 10 BUT SKIP 5TH ITERATION

userNumber=int(input("Enter the number:"))
for i in range(1,11):
    if(i==5):
        continue
    else:
        print(userNumber,"x",i,"=",userNumber*i)
