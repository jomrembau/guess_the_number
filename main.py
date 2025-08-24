from tkinter import *
import tkinter as tk
import random

number_of_attempts = 0
random_num_to_guess = random.randint(1,100)

def clear_game_widgets():
    for widget in win.winfo_children():
        if widget != play_button:
            widget.destroy()

def easy_level():
    global number_of_attempts, random_num_to_guess
    number_of_attempts = 5
    random_num_to_guess = random.randint(1, 100)
    main_game()

def hard_level():
    global number_of_attempts, random_num_to_guess
    number_of_attempts = 10
    random_num_to_guess = random.randint(1, 100)
    main_game()

def main_game():
    global user_entry,guess_button, num_attempts_label
    num_attempts_label = Label(text=f"You have {number_of_attempts} attempts to guess the number ", font=("Verdana",13), bg="black", fg="white", pady=15)
    num_attempts_label.pack(side=TOP)

    guess_button = Button(text="Make a guess: ", font=("Verdana", 13), bg="black", fg="white", command=get_number)
    guess_button.pack(side=TOP, pady=15)

    user_entry = Entry(font=("Verdana",13), bg="silver", fg="black", justify="center")
    user_entry.pack(side=TOP)
    user_entry.focus_set()


def get_number():
    global user_entry, guess_button, random_num_to_guess, number_of_attempts,num_attempts_label

    guessed_number = user_entry.get()

    if not guessed_number.isdigit():
        main_title.config(text="⚠ Please enter numbers only.")
        win.after(2000, lambda: main_title.config(text="I'm thinking of a number between 1 and 100."))
        return

    guessed_number = int(guessed_number)

    if guessed_number > random_num_to_guess:
        main_title.config(text="⬇ Guess lower! Your number is too high.")
        number_of_attempts -= 1
        num_attempts_label.config(text=f"You have {number_of_attempts} attempts to guess the number ")
        user_entry.delete(0, END)
    elif guessed_number < random_num_to_guess:
        main_title.config(text="⬆ Guess higher! Your number is too low.")
        number_of_attempts -= 1
        num_attempts_label.config(text=f"You have {number_of_attempts} attempts to guess the number ")
        user_entry.delete(0, END)
    else:
        main_title.config(text=f"✅ Correct! The number to guess is {random_num_to_guess}.")
        guess_button.config(state="disabled")
        return

    if number_of_attempts == 0:
        main_title.config(text=f"⚠ Game over! The number to guess is {random_num_to_guess}.")
        guess_button.config(state="disabled")

def start_game():
    clear_game_widgets()
    global main_title
    main_title = Label(win, text="I'm thinking of a number between 1 and 100.", font=("Verdana",13), bg="black", fg="white")
    main_title.pack(side=TOP, pady=20)

    easy_level_button = Button(win, text="Easy", font=("Verdana",20), bg="black", fg="white",
                               command=lambda: (easy_level(), easy_level_button.destroy(),hard_level_button.destroy() ))
    easy_level_button.pack(side=LEFT, padx=100)

    hard_level_button = Button(win, text="Hard", font=("Verdana",20), bg="black", fg="white",
                               command=lambda: (hard_level(), easy_level_button.destroy(),hard_level_button.destroy()))
    hard_level_button.pack(side=LEFT, padx=100)

win = tk.Tk()

win.title("Guess The Number")
win.geometry("600x400")
win.config(bg="black")


main_title = Label(text="Guess The Number", font=("Verdana",25), bg="black", fg="white", pady=30)
main_title.pack(side=TOP)

play_button = Button(text="Play a Game", font=("Verdana", 12), bg="black", fg="white", command=start_game)
play_button.pack(side=BOTTOM, pady=20)


win.mainloop()