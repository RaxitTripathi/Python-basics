# sum of even number

userNumber=int(input("Enter the number:"))
evenSum=0

for i in range(1,userNumber+1):
    if(i%2==0):
        evenSum+=i
        
print(evenSum)
    



