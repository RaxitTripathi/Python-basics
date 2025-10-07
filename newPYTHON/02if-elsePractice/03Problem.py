# Fruit Ripeness Checker
# Problem: Determine if a fruit is ripe, overripe, or unripe based on its color.
# (e.g., Banana: Green → Unripe, Yellow → Ripe, Brown → Overrip

fruit=input("Enter the name of fruit-:")
fruitColor=input("Enter the color of fruit(Green,Yellow,Brown)->").lower()

if(fruitColor=='green'):
    print("Unripe")
elif(fruitColor=='yellow'):
    print("Ripe")
elif(fruitColor=='brown'):
    print("Overripe")

