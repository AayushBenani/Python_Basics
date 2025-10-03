import random
Rock = "r"
Scissor = "s"
Paper = "p"
choices = (Rock, Paper, Scissor)
while True:
    user_choice = input("Your choice R/P/S").lower()
    if user_choice not in choices:
        print('Invalid choice!')
        continue
    computer_choice = random.choice(choices)
    print('You choose: ', user_choice)
    print('Computer choose: ', computer_choice)
    if user_choice == computer_choice:
        print('Tie')
    elif (
    (user_choice == Rock and computer_choice == Scissor) or 
    (user_choice == Scissor and computer_choice == Paper) or 
    (user_choice == Paper and computer_choice == Rock)):
        print('You win')
    else:
        print('You lose')  
    should_continue = input('Continue? (y/n): ').lower()
    if should_continue == 'n':
      break

