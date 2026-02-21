import tkinter as tk
import random

# Initialize main window
root = tk.Tk()
root.title("Rock Paper Scissors Game")
root.geometry("400x400")

# Global score variables
user_score = 0
computer_score = 0

choices = ["Rock", "Paper", "Scissors"]

# Function to determine winner
def play(user_choice):
    global user_score, computer_score
    
    computer_choice = random.choice(choices)
    
    result_text.set(f"You chose: {user_choice}\nComputer chose: {computer_choice}")
    
    if user_choice == computer_choice:
        winner_text.set("It's a Tie!")
        
    elif (user_choice == "Rock" and computer_choice == "Scissors") or \
         (user_choice == "Paper" and computer_choice == "Rock") or \
         (user_choice == "Scissors" and computer_choice == "Paper"):
        winner_text.set("You Win! 🎉")
        user_score += 1
        
    else:
        winner_text.set("Computer Wins! 😢")
        computer_score += 1
    
    score_text.set(f"Score\nYou: {user_score} | Computer: {computer_score}")

# Tkinter Variables
result_text = tk.StringVar()
winner_text = tk.StringVar()
score_text = tk.StringVar()

# Labels
tk.Label(root, text="Rock Paper Scissors Game", font=("Arial", 16, "bold")).pack(pady=10)
tk.Label(root, textvariable=result_text, font=("Arial", 12)).pack(pady=10)
tk.Label(root, textvariable=winner_text, font=("Arial", 12, "bold")).pack(pady=10)
tk.Label(root, textvariable=score_text, font=("Arial", 12)).pack(pady=10)

# Buttons
tk.Button(root, text="Rock", width=15, command=lambda: play("Rock")).pack(pady=5)
tk.Button(root, text="Paper", width=15, command=lambda: play("Paper")).pack(pady=5)
tk.Button(root, text="Scissors", width=15, command=lambda: play("Scissors")).pack(pady=5)

# Run app
root.mainloop()
