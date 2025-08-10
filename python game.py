import random

def get_user_choice():
print("\nChoose one: rock, paper, scissors")
choice = input("Your choice: ").lower()
while choice not in ['rock', 'paper', 'scissors']:
print("Invalid input. Try again.")
choice = input("Your choice: ").lower()
return choice

def get_computer_choice():
return random.choice(['rock', 'paper', 'scissors'])

def determine_winner(user, computer):
if user == computer:
return 'draw'
elif (user == 'rock' and computer == 'scissors') or \
(user == 'paper' and computer == 'rock') or \
(user == 'scissors' and computer == 'paper'):
return 'user'
else:
return 'computer'

def play_game():
user_score = 0
computer_score = 0

print("🎮 Welcome to Rock-Paper-Scissors Game!")  

while True:  
    user = get_user_choice()  
    computer = get_computer_choice()  
    print(f"Computer chose: {computer}")  

    result = determine_winner(user, computer)  
    if result == 'draw':  
        print("It's a draw!")  
    elif result == 'user':  
        print("You win this round!")  
        user_score += 1  
    else:  
        print("Computer wins this round!")  
        computer_score += 1  

    print(f"Score → You: {user_score} | Computer: {computer_score}")  

    play_again = input("Do you want to play again? (yes/no): ").lower()  
    if play_again != 'yes':  
        print("Thanks for playing!")  
        break

if name == "main":
play_game()