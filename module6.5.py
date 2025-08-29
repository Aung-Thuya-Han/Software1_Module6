first_list = []
second_list = []
user_input = input("Enter a number\n")

while user_input != "":
    first_list.append(int(user_input))
    user_input = input("Enter a number\n")

def only_even_numbers(numbers):
    for number in numbers:
        if number % 2 == 0:
            second_list.append(number)

    print(f"The original list is {first_list}")
    print(f"The final list is {second_list}")

only_even_numbers(first_list)