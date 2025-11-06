import random
import tkinter as tk
from tkinter import messagebox

# Initialize scoreboard
user_score = 0
computer_score = 0
draw_score = 0
user_history = []  # For AI learning

# --- AI Logic ---
def computer_ai_choice():
    if len(user_history) < 3:
        return random.choice(['Rock', 'Paper', 'Scissors'])
    most_common = max(set(user_history), key=user_history.count)
    if most_common == 'Rock':
        return 'Paper'
    elif most_common == 'Paper':
        return 'Scissors'
    else:
        return 'Rock'

# --- Game Play ---
def play(user_choice):
    global user_score, computer_score, draw_score
    # Show "Computer is thinking..."
    result_text.set("🤔 Computer is choosing...")
    result_label.config(fg="gray")
    root.after(1000, lambda: complete_round(user_choice))

def complete_round(user_choice):
    global user_score, computer_score, draw_score
    user_history.append(user_choice)
    computer_choice = computer_ai_choice()

    # Decide winner and set result text color
    if user_choice == computer_choice:
        result_text.set("It's a Draw!")
        result_label.config(fg="gray")
        draw_score += 1
    elif (user_choice == 'Rock' and computer_choice == 'Scissors') or \
         (user_choice == 'Paper' and computer_choice == 'Rock') or \
         (user_choice == 'Scissors' and computer_choice == 'Paper'):
        result_text.set("You Win!")
        result_label.config(fg="green")
        user_score += 1
    else:
        result_text.set("Computer Wins!")
        result_label.config(fg="red")
        computer_score += 1

    computer_choice_text.set(f"Computer chose: {computer_choice}")
    update_scoreboard()

    # Disable choice buttons until Play Again
    for btn in choice_buttons:
        btn.config(state="disabled")

    play_again_btn.pack(pady=10)
    exit_btn.pack(pady=5)

# --- Play Again ---
def play_again():
    result_text.set("")
    computer_choice_text.set("")
    result_label.config(fg="blue")  # Reset default color

    for btn in choice_buttons:
        btn.config(state="normal")

    play_again_btn.pack_forget()
    exit_btn.pack_forget()

# --- Update Scoreboard ---
def update_scoreboard():
    score_text.set(f"User: {user_score}  |  Computer: {computer_score}  |  Draws: {draw_score}")

# --- Exit Game ---
def exit_game():
    if messagebox.askyesno("Exit", "Do you really want to quit?"):
        root.destroy()

# --- GUI Setup ---
root = tk.Tk()
root.title("Rock-Paper-Scissors Game")
root.geometry("420x380")
root.resizable(False, False)

result_text = tk.StringVar()
computer_choice_text = tk.StringVar()
score_text = tk.StringVar()
score_text.set("User: 0  |  Computer: 0  |  Draws: 0")

tk.Label(root, text="Choose Rock, Paper, or Scissors", font=("Arial", 14)).pack(pady=10)
tk.Label(root, textvariable=computer_choice_text, font=("Arial", 12)).pack(pady=5)
result_label = tk.Label(root, textvariable=result_text, font=("Arial", 14, "bold"), fg="blue")
result_label.pack(pady=10)
tk.Label(root, textvariable=score_text, font=("Arial", 12, "bold")).pack(pady=5)

# Buttons
button_frame = tk.Frame(root)
button_frame.pack(pady=10)

btn_rock = tk.Button(button_frame, text="🪨 Rock", width=10, command=lambda: play('Rock'))
btn_paper = tk.Button(button_frame, text="📄 Paper", width=10, command=lambda: play('Paper'))
btn_scissors = tk.Button(button_frame, text="✂️ Scissors", width=10, command=lambda: play('Scissors'))

btn_rock.grid(row=0, column=0, padx=5)
btn_paper.grid(row=0, column=1, padx=5)
btn_scissors.grid(row=0, column=2, padx=5)

choice_buttons = [btn_rock, btn_paper, btn_scissors]

# Play Again & Exit Buttons
play_again_btn = tk.Button(root, text="Play Again", width=15, command=play_again)
exit_btn = tk.Button(root, text="Exit", width=10, command=exit_game, bg="white", fg="red")

root.mainloop()
