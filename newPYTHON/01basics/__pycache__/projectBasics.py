

while True:
    print("""ONLINE CALCULATOR USING PYTHON
CHOOSE OPTION
1 -> ADD
2 -> SUBTRACT
3 -> MULTIPLICATION
4 -> DIVISION
5 -> MODULUS
6 -> EXIT""")

    choice=input("Enter an number:")
    num1=float(input("Enter first number:"))
    num2=float(input("Enter second number:"))

    match choice:
        case '1':
            print(f"ADDITION={num1+num2}")
        case '2':
            print(f"SUBSTRACTION={num1-num2}")
        case '3':
            print(f"Multiplication={num1*num2}")
        case '4':
            print(f"Division={num1/num2}")
        case '5':
            print(f"Modulus={num1%num2}") 
        case '6':
            break    
        case _:
            print("INVALID CHOICE")                   