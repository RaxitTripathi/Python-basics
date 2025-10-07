# Find first non repeated char in given string
character=input("Enter an string->")

for char in character:
    if character.count(char)==1:
        print("First non repeated character from given string is =",char)
        break
