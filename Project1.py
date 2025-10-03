import random 
no_rolls = 0
while True:
    user_input = input("Roll the dice? Y/N").lower()
    if user_input == "yes":
        no_die = int(input("How many dies to roll?"))
        results = []
        for i in range(no_die):
            results.append(random.randint(1,6)) 
        print(tuple(results))
        no_rolls += no_die
    elif user_input == "no":
        print(f"Thank you number of rolls {no_rolls}")
        break
    else:   
        print("Enter a valid input")

