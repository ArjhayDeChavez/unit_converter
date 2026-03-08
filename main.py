#!/usr/bin/env python3

def length_converter():
    print("\nLength Converter")
    print("1. Meters to Feet")
    print("2. Feet to Meters")
    print("3. Kilometers to Miles")
    print("4. Miles to Kilometers")
    print("5. Centimeters to Inches")
    print("6. Inches to Centimeters")
    print("7. Yards to Meters")
    print("8. Meters to Yards")
    print("9. Back to Main Menu")

    choice = input("Choose an option: ").strip()

    if choice == '1':
        meters = float(input("Enter meters: "))
        feet = meters * 3.28084
        print(f"{meters} meters = {feet:.2f} feet")
    elif choice == '2':
        feet = float(input("Enter feet: "))
        meters = feet / 3.28084
        print(f"{feet} feet = {meters:.2f} meters")
    elif choice == '3':
        km = float(input("Enter kilometers: "))
        miles = km * 0.621371
        print(f"{km} kilometers = {miles:.2f} miles")
    elif choice == '4':
        miles = float(input("Enter miles: "))
        km = miles / 0.621371
        print(f"{miles} miles = {km:.2f} kilometers")
    elif choice == '5':
        cm = float(input("Enter centimeters: "))
        inches = cm * 0.393701
        print(f"{cm} cm = {inches:.2f} inches")
    elif choice == '6':
        inches = float(input("Enter inches: "))
        cm = inches * 2.54
        print(f"{inches} inches = {cm:.2f} cm")
    elif choice == '7':
        yards = float(input("Enter yards: "))
        meters = yards * 0.9144
        print(f"{yards} yards = {meters:.2f} meters")
    elif choice == '8':
        meters = float(input("Enter meters: "))
        yards = meters * 1.09361
        print(f"{meters} meters = {yards:.2f} yards")
    elif choice == '9':
        return
    else:
        print("Invalid choice. Please try again.")
    length_converter()

def weight_converter():
    print("\nWeight Converter")
    print("1. Kilograms to Pounds")
    print("2. Pounds to Kilograms")
    print("3. Grams to Ounces")
    print("4. Ounces to Grams")
    print("5. Metric Tons to Kilograms")
    print("6. Kilograms to Metric Tons")
    print("7. Pounds to Stones")
    print("8. Stones to Pounds")
    print("9. Back to Main Menu")

    choice = input("Choose an option: ").strip()

    if choice == '1':
        kg = float(input("Enter kilograms: "))
        lbs = kg * 2.20462
        print(f"{kg} kg = {lbs:.2f} lbs")
    elif choice == '2':
        lbs = float(input("Enter pounds: "))
        kg = lbs / 2.20462
        print(f"{lbs} lbs = {kg:.2f} kg")
    elif choice == '3':
        grams = float(input("Enter grams: "))
        ounces = grams * 0.035274
        print(f"{grams} grams = {ounces:.2f} ounces")
    elif choice == '4':
        ounces = float(input("Enter ounces: "))
        grams = ounces / 0.035274
        print(f"{ounces} ounces = {grams:.2f} grams")
    elif choice == '5':
        tons = float(input("Enter metric tons: "))
        kg = tons * 1000
        print(f"{tons} metric tons = {kg:.2f} kg")
    elif choice == '6':
        kg = float(input("Enter kilograms: "))
        tons = kg * 0.001
        print(f"{kg} kg = {tons:.4f} metric tons")
    elif choice == '7':
        lbs = float(input("Enter pounds: "))
        stones = lbs * 0.0714286
        print(f"{lbs} lbs = {stones:.2f} stones")
    elif choice == '8':
        stones = float(input("Enter stones: "))
        lbs = stones * 14
        print(f"{stones} stones = {lbs:.2f} lbs")
    elif choice == '9':
        return
    else:
        print("Invalid choice. Please try again.")
    weight_converter()

def temperature_converter():
    print("\nTemperature Converter")
    print("1. Celsius to Fahrenheit")
    print("2. Fahrenheit to Celsius")
    print("3. Celsius to Kelvin")
    print("4. Kelvin to Celsius")
    print("5. Back to Main Menu")

    choice = input("Choose an option: ").strip()

    if choice == '1':
        c = float(input("Enter Celsius: "))
        f = (c * 9/5) + 32
        print(f"{c}°C = {f:.2f}°F")
    elif choice == '2':
        f = float(input("Enter Fahrenheit: "))
        c = (f - 32) * 5/9
        print(f"{f}°F = {c:.2f}°C")
    elif choice == '3':
        c = float(input("Enter Celsius: "))
        k = c + 273.15
        print(f"{c}°C = {k:.2f} K")
    elif choice == '4':
        k = float(input("Enter Kelvin: "))
        c = k - 273.15
        print(f"{k} K = {c:.2f}°C")
    elif choice == '5':
        return
    else:
        print("Invalid choice. Please try again.")
    temperature_converter()

def area_converter():
    print("\nArea Converter")
    print("1. Square Meters to Square Feet")
    print("2. Square Feet to Square Meters")
    print("3. Square Kilometers to Square Miles")
    print("4. Square Miles to Square Kilometers")
    print("5. Acres to Square Meters")
    print("6. Square Meters to Acres")
    print("7. Hectares to Acres")
    print("8. Acres to Hectares")
    print("9. Back to Main Menu")

    choice = input("Choose an option: ").strip()

    if choice == '1':
        sqm = float(input("Enter square meters: "))
        sqft = sqm * 10.7639
        print(f"{sqm} sq m = {sqft:.2f} sq ft")
    elif choice == '2':
        sqft = float(input("Enter square feet: "))
        sqm = sqft / 10.7639
        print(f"{sqft} sq ft = {sqm:.2f} sq m")
    elif choice == '3':
        sqkm = float(input("Enter square kilometers: "))
        sqmi = sqkm * 0.386102
        print(f"{sqkm} sq km = {sqmi:.2f} sq mi")
    elif choice == '4':
        sqmi = float(input("Enter square miles: "))
        sqkm = sqmi / 0.386102
        print(f"{sqmi} sq mi = {sqkm:.2f} sq km")
    elif choice == '5':
        acres = float(input("Enter acres: "))
        sqm = acres * 4046.86
        print(f"{acres} acres = {sqm:.2f} sq m")
    elif choice == '6':
        sqm = float(input("Enter square meters: "))
        acres = sqm * 0.000247105
        print(f"{sqm} sq m = {acres:.6f} acres")
    elif choice == '7':
        hectares = float(input("Enter hectares: "))
        acres = hectares * 2.47105
        print(f"{hectares} hectares = {acres:.2f} acres")
    elif choice == '8':
        acres = float(input("Enter acres: "))
        hectares = acres * 0.404686
        print(f"{acres} acres = {hectares:.2f} hectares")
    elif choice == '9':
        return
    else:
        print("Invalid choice. Please try again.")
    area_converter()

def main():
    while True:
        print("\nUnit Converter")
        print("1. Length")
        print("2. Weight")
        print("3. Temperature")
        print("4. Area")
        print("5. Exit")

        choice = input("Choose a category: ").strip()

        if choice == '1':
            length_converter()
        elif choice == '2':
            weight_converter()
        elif choice == '3':
            temperature_converter()
        elif choice == '4':
            area_converter()
        elif choice == '5':
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()