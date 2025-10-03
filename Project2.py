import random
while True:
    try:
        max_num = int(input("Enter the highest number"))
        min_num = int(input("Enter the lowest number"))
        if(max_num <= min_num):
             print("The maximum number should be greater than the minimum number")
        else:
             break
    except ValueError:
         print("Enter a valid Integer")
         
ans_num = random.randint(min_num, max_num)
max_guesses = 5
no_guess = 0
while no_guess < max_guesses:
        try:
            guess_num = int(input("Guess a number"))
            if (ans_num > guess_num):
                print("Too low")
                no_guess+=1
            elif (ans_num < guess_num):
                print("Too high")
                no_guess+=1
            else:
                print(f"You guessed it right! After {no_guess} guesses")

                break
        except ValueError:
                print("Enter a valid number")
if no_guess == max_guesses and guess_num != ans_num:
     print(f"Out of guesses! The correct number was {ans_num}")
