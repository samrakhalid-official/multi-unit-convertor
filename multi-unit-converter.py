print("_____________________")
print("\nMulti Unit Converter")
print("_____________________")

print("\n1. Kilometers to Meters")
print("2. Meters to Kilometers")
print("3. Inches to Centimeters")
print("4. Centimeters to Inches")
print("5. Feet to Meters")
print("6. Meters to Feet")
print("7. Miles to Kilometers")
print("8. Kilometers to Miles")

print("_________________________")
choice = int(input("\nEnter your choice (1-8): "))
print("_________________________")

if choice == 1:
    kilometers = float(input("Enter Kilometers: "))
    meters = kilometers * 1000
    print("Meters =", meters)

elif choice == 2:
    meters = float(input("Enter Meters: "))
    kilometers = meters / 1000
    print("Kilometers =", kilometers)

elif choice == 3:
    inches = float(input("Enter Inches: "))
    centimeters = inches * 2.54
    print("Centimeters =", centimeters)

elif choice == 4:
    centimeters = float(input("Enter Centimeters: "))
    inches = centimeters / 2.54
    print("Inches =", inches)

elif choice == 5:
    feet = float(input("Enter Feet: "))
    meters = feet * 0.3048
    print("Meters =", meters)

elif choice == 6:
    meters = float(input("Enter Meters: "))
    feet = meters / 0.3048
    print("Feet =", feet)

elif choice == 7:
    miles = float(input("Enter Miles: "))
    kilometers = miles * 1.60934
    print("Kilometers =", kilometers)

elif choice == 8:
    kilometers = float(input("Enter Kilometers: "))
    miles = kilometers / 1.60934
    print("Miles =", miles)

else:
    print("Invalid Choice!")