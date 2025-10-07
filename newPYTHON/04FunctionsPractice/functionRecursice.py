def factorial(n):
    if(n<=0):
        return 1
    else:
        return (n*factorial(n-1))
    
userInput=int(input("Enter number you want factorial of:")) 
print(f"Factorial of {userInput} is {factorial(userInput)}")   
