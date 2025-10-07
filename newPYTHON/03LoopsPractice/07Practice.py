userInput = int(input("Enter a number: "))

prime = 1  # assume prime
for i in range(2, userInput):
    if userInput % i == 0:
        prime = 0
        break   

if prime == 1 and userInput > 1:  # prime numbers are > 1
    print("Prime number")
else:
    print("Not a prime number")
