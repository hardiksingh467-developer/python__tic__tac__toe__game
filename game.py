# Tic Tac Toe Game using Tkinter GUI

import tkinter as tk # Tkinter helps us windows, buttons , labels, and many more GUI elements.

# now we will create a message box which will be used to show any message in a game
from tkinter import messagebox as messagebox

# now we will create a function which will check of the winner exist on every button click
# for this we will create a list which will have 8 possible combination to win the game, these combination will be 3 horizontal, 3 vertical and 2 diagonal lines

def checkWinner():
    winningCombo = [[0, 1, 2], [3, 4, 5], [6, 7, 8], 
                  [0, 3, 6], [1, 4, 7], [2, 5, 8], 
                  [0, 4, 8], [2, 4, 6]]
    
    for combo in winningCombo:
        if buttons[combo[0]]['text'] == buttons[combo[1]]['text'] == buttons[combo[2]]['text'] != "":
            buttons[combo[0]].config(bg="lightgreen")
            buttons[combo[1]].config(bg="lightgreen")
            buttons[combo[2]].config(bg="lightgreen")
            messagebox.showInfo("Tic-Tac-Toe", f"Player {buttons[combo[0]]['text']} wins!")
            root.quit()

# Now we will create a function, this function will ensure print the symbol of the player where they click

def buttonClick(index):
    global currentPlayer  # Needed to modify the global variable
    if buttons[index]["text"] == "" and not gameOver:
        buttons[index]["text"] = currentPlayer
        checkWinner()
        currentPlayer = "O" if currentPlayer == "X" else "X"
        label.config(text=f"Player {currentPlayer}'s turn")

# Now we create a function to switch players

def togglePlayer():
    global currentPlayer
    currentPlayer = "O" if currentPlayer == "X" else "X"
    label.config(text=f"Player {currentPlayer}'s turn")

# Now we will create a root window which comes from tkinter module

# The title of this window will be Tic Tac Toe Game and the variable will be called root
root = tk.Tk()
root.title("Tic Tac Toe Game")

# A Lambda function is an anonymous function that is written in a single line
# The buttons will be stored in a list called buttons
# To create these buttons we will use list comprehension which is a Python trick, where we can create a list in a single line

buttons = [tk.Button(root, text="", font=('normal', 25), width=6, height=2,
                     command=lambda index=i: buttonClick(index)) for i in range(9)]

# Now we will arrange these buttons in a 3x3 grid
# For this we will use enumerate function which will give us the index and the button itself
# Then we will use grid method which will set the buttons in a row and column format

for i, button in enumerate(buttons):
    button.grid(row=i//3, column=i%3)

currentPlayer = "X"
gameOver = False
label = tk.Label(root, text=f"Player {currentPlayer}'s turn", font=('normal', 15))
label.grid(row=3, column=0, columnspan=3)

root.mainloop()