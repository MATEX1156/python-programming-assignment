# rock_paper_scissors.py - Client 27
import random

def run_match():
    print("☘️☘️☘️☘️☘️")
    print("Interactive Rock, Paper, Scissors Terminal Application")
    print("☘️☘️☘️☘️☘️")
    
    valid_moves = ["rock", "paper", "scissors"]
    
    while True:
        player_input = input("Enter rock, paper, or scissors (or enter 'exit' to quit): ").strip().lower()
        
        if player_input == 'exit':
            print("Closing application framework. Goodbye!")
            break
            
        if player_input not in valid_moves:
            print("Input code unknown. Please verify word construction and try again.\n")
            continue
            
        # Select computer element randomly
        ai_move = random.choice(valid_moves)
        print("Your Move: " + player_input)
        print("Computer Move: " + ai_move)
        
        # Determine score outcomes via conditional logic rules
        if player_input == ai_move:
            print("Outcome: The round ended in a gridlock tie!")
        elif (player_input == "rock" and ai_move == "scissors") or \
             (player_input == "scissors" and ai_move == "paper") or \
             (player_input == "paper" and ai_move == "rock"):
            print("Outcome: Victory! You won this specific round.")
        else:
            print("Outcome: Defeat. The computer won this round.")
        print("☘️☘️☘️☘️☘️\n")

if __name__ == '__main__':
    run_match()
