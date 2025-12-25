from Dice_art import dice_art
import random



def Display_Dice(Random_number, i):
    x = dice_art[Random_number][i]
    print("  ", x)

# Display_Dice(3, 0)
# Display_Dice(3, 1)
# Display_Dice(3, 2)
# Display_Dice(3, 3)
# Display_Dice(3, 4)

def main():
    is_running = True
    while is_running:
        Number_of_Dices = str(input("Enter the Number of Dice: ")) 

        if not Number_of_Dices.isnumeric() or len(Number_of_Dices) != 1:
            print("Invalid input!")
            continue
        Number_of_Dices = int(Number_of_Dices)
        # 2
        my_list = []
        # Generate i random Numbers 
        for i in range(Number_of_Dices):
            Random_number = random.randint(1, 6)
            my_list.append(Random_number)
        
        for i in range(Number_of_Dices):
            Random_number = my_list[i]
            Display_Dice(Random_number, i)
        
main()

        