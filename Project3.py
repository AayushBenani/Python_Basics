import random 

while True:
    try:
        game = input("Do you want to play Y/N").upper()
        if(game == "Y"):
            letters = ['R', 'S', 'P']
            try:
                user_input = input("Choose R/P/S: ").upper()
                print("You choose: ", user_input)
                if user_input in letters:
                    system_choice = random.choice(letters).upper()
                    print("System choose: ",system_choice)
                    if (user_input == "R"):
                        if(system_choice == "R"):
                            print("You draw")
                        if(system_choice == "P"):
                            print("You loss")
                        if(system_choice == "S"):
                            print("You win")
                    if (user_input == "P"):
                        if(system_choice == "R"):
                            print("You win")
                        if(system_choice == "P"):
                            print("You draw")
                        if(system_choice == "S"):
                            print("You loss")
                    if (user_input == "S"):
                        if(system_choice == "R"):
                            print("You loss")
                        if(system_choice == "P"):
                            print("You win")
                        if(system_choice == "S"):
                            print("You draw")
                else:
                    print("Enter a valid input")
            except ValueError:
                print("Enter a valid input")
        elif(game == "N"):
            print("Thank You")
            break
        else:
            print("Enter a valid input")
    except ValueError:
        print("Enter a valid input")

