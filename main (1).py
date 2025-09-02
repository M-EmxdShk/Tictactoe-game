import tkinter as tk
from tkinter import messagebox
import random

# Create the main game window
root = tk.Tk()
root.title("Tic Tac Toe - Play vs AI")

board = [" " for _ in range(9)]
buttons = []
player_turn = True  # Prevent multiple inputs

def reset_game():
    global board, player_turn
    board = [" " for _ in range(9)]
    player_turn = True
    for btn in buttons:
        btn.config(text=" ", state="normal")

def check_win(player):
    win_conditions = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],
        [0, 3, 6], [1, 4, 7], [2, 5, 8],
        [0, 4, 8], [2, 4, 6]
    ]
    return any(all(board[i] == player for i in combo) for combo in win_conditions)

def is_draw():
    return all(cell != " " for cell in board)

def handle_click(index):
    global player_turn
    if not player_turn or board[index] != " ":
        return

    board[index] = "X"
    buttons[index].config(text="X", state="disabled")
    player_turn = False

    if check_win("X"):
        end_game("🎉 You win!")
        return
    elif is_draw():
        end_game("It's a draw!")
        return

    root.after(500, ai_move)

def ai_move():
    global player_turn

    # Step 1: Win if possible
    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            if check_win("O"):
                update_button(i, "O")
                end_game("😢 You lose. AI wins!")
                return
            board[i] = " "

    # Step 2: Block player
    for i in range(9):
        if board[i] == " ":
            board[i] = "X"
            if check_win("X"):
                board[i] = "O"
                update_button(i, "O")
                player_turn = True
                return
            board[i] = " "

    # Step 3: Random move
    available = [i for i in range(9) if board[i] == " "]
    if available:
        move = random.choice(available)
        board[move] = "O"
        update_button(move, "O")

    if check_win("O"):
        end_game("😢 You lose. AI wins!")
    elif is_draw():
        end_game("It's a draw!")
    else:
        player_turn = True

def update_button(index, text):
    buttons[index].config(text=text, state="disabled")

def end_game(message):
    global player_turn
    player_turn = False
    messagebox.showinfo("Game Over", message)
    for btn in buttons:
        btn.config(state="disabled")

# Build the grid of buttons
frame = tk.Frame(root, padx=20, pady=20, bg="#f0f0f0")
frame.pack()

for i in range(9):
    btn = tk.Button(frame, text=" ", font=('Helvetica', 24, 'bold'), width=5, height=2,
                    command=lambda i=i: handle_click(i), bg="white", fg="black", relief="groove")
    btn.grid(row=i//3, column=i%3, padx=5, pady=5)
    buttons.append(btn)

# Reset button
reset_btn = tk.Button(root, text="🔁 Restart Game", font=('Helvetica', 14), command=reset_game, bg="#4CAF50", fg="white")
reset_btn.pack(pady=10)

# Start the GUI loop
root.mainloop()
