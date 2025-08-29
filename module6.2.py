import random
user_choice = input("How many sides do you want?\n")

def rolling_dice():
    com_choice = random.randint(1, int(user_choice))
    while com_choice != int(user_choice):
        print(f"The computer rolls {com_choice}.")
        com_choice = random.randint(1, int(user_choice))
    else:
        print(f"The computer rolls {user_choice} and it ends.")

rolling_dice()