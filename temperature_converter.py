# Temperature Converter - Simple Version
# This program converts temperatures between Fahrenheit and Celsius
print("Hi! I'm your temperature assistant. What would you like to convert today?")
print("\n Would you like to covert:")
print("A) F to C")
print('B) C to F') 
choice = input("\nEnter A or B: ")
if choice == "a" or choice == "A":
    try:
        Fahrenheit = float(input("Enter Fahrenheit: "))
        Celsius = (Fahrenheit - 32) / 1.8
        print("Celsius: " , Celsius)
    except:
        print("Wrong input please try again.")

elif choice == "b" or choice == "B":
    try:
        Celsius = float(input("Enter Celsius: "))
        Fahrenheit = (Celsius * 1.8) + 32
        print("Fahrenheit: " , Fahrenheit)
    except:
        print("Wrong input please try again.")


else:
    print("Wrong input please try again.")