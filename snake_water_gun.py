import random

computer = random.choice([-1, 0, 1])

you = int(input("Enter your number (-1, 0, or 1): "))
if you not in [-1, 0, 1]:
    print("Invalid input! Please enter -1, 0, or 1.")
else:

    dictionary = {1 : "Snake", -1 : "Water", 0 : "Gun"}

    print(f"You chose {dictionary[you]}\nComputer chose {dictionary[computer]}")

    if computer == you:
        print("Its a draw")
    else:
        if computer == 0 and you == 1:  #-1
            print("Computer wins!")
        elif computer == 1 and you == 0:  #1
            print("You wins!")
        elif computer == -1 and you == 1:   #-2
            print("You wins!")
        elif computer == 1 and you == -1:  #2
            print("Computer wins!")
        elif computer == 0 and you == -1:  #1
            print("You wins!")
        elif computer == -1 and you == 0:   #-1
            print("Computer wins!")
        else:
            print("Oops! Something went wrong")

#Just for insight. Reduces code readability but works 
#Below logic works on the calculation of computer minus you

# if((computer - you) == -1 or (computer - you) == 2):
#     print("Computer wins!")
# else:
#     print("You win")