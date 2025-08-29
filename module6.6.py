import math

first_pizza_diameter = float(input("First pizza diameter\n"))
first_pizza_price = float(input("First pizza price\n"))
second_pizza_diameter = float(input("Second pizza diameter\n"))
second_pizza_price = float(input("Second pizza price\n"))

def choosing_pizza(diameter, price):
    area = (math.pi * (diameter ** 2)) / 4
    area_in_meter = area * (10 ** -4)
    unit_price = price / area_in_meter
    return unit_price

choosing_pizza(first_pizza_diameter, first_pizza_price)
unit_price_for_first = choosing_pizza(first_pizza_diameter,first_pizza_price)
print()
choosing_pizza(second_pizza_diameter, second_pizza_price)
unit_price_for_second = choosing_pizza(second_pizza_diameter,second_pizza_price)

if unit_price_for_first > unit_price_for_second:
    print('Choose second pizza.')
elif unit_price_for_first == unit_price_for_second:
    print('Choose whichever you like.')
else:
    print('Choose first pizza.')