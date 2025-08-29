numbers = []

user_input = input("Choose a number\n")

while user_input != '':
    numbers.append(int(user_input))
    user_input = input("Choose a number\n")

def total_sum(numbers):
    result = sum(numbers)
    print(f"The total is: {result}")


total_sum(numbers)
