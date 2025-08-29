def unit_changing(user_gallon):

    while user_gallon >= 0:
        result = user_gallon * 3.785
        result = round(result, 3)
        print(f"{user_gallon} gallons is equal to {result} liters.")
        user_gallon = float(input("How many gallons do you want to convert?\n"))

unit = float(input("How many gallons do you want to convert?\n"))
unit_changing(unit)