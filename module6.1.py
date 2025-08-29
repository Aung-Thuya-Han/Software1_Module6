import random

def rolling_dice():
    com_choice = random.randint(1, 6)
    while com_choice != 6:
        print(f"The computer rolls {com_choice}.")
        com_choice = random.randint(1, 6)
    else:
        print("The computer rolls 6 and it ends.")

rolling_dice()