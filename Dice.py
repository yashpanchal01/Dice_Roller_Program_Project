from Dice_art import dice_art
import random



def Display_Dice(Random_number):
    for line in dice_art[Random_number]:
        print(line)
    print('')
    


def main():
    is_running = True
    while is_running:
        Number_of_Dices = str(input("Enter the Number of Dice: ")) 

        if not Number_of_Dices.isnumeric() or len(Number_of_Dices) != 1:
            print("Invalid input!")
            continue
        Number_of_Dices = int(Number_of_Dices)
        # 2
        Total = 0
        my_list = []
        # Generate i random Numbers 
        for i in range(Number_of_Dices):
            Random_number = random.randint(1, 6)
            Total += Random_number
            my_list.append(Random_number)
        
        for i in my_list:
            Display_Dice(i)
        #need nested if loop 

        print("The Total is: ", Total)

        quite = input("Want to continue? y/n ")
        if quite.lower() == 'y':
            continue 
        elif quite.lower() == 'n':
            break
main()

