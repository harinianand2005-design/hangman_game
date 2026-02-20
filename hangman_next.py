import tkinter as tk
import random

easy_words = ["cat", "dog", "sun", "pen"]
medium_words = ["python", "coding", "intern"]
hard_words = ["developer", "automation", "algorithm"]

current_words = easy_words
score = 0

hangman_stages = [
"""
  -----
  |   |
      |
      |
      |
      |
========
""",
"""
  -----
  |   |
  O   |
      |
      |
      |
========
""",
"""
  -----
  |   |
  O   |
  |   |
      |
      |
========
""",
"""
  -----
  |   |
  O   |
 /|   |
      |
      |
========
""",
"""
  -----
  |   |
  O   |
 /|\  |
      |
      |
========
""",
"""
  -----
  |   |
  O   |
 /|\  |
 /    |
      |
========
""",
"""
  -----
  |   |
  O   |
 /|\  |
 / \  |
      |
========
"""
]

word = ""
guessed = []
lives = 6


def start_game():
    global word, guessed, lives
    word = random.choice(current_words)
    guessed = []
    lives = 6
    result_label.config(text="")
    update_display()
    enable_buttons()


def update_display():
    display_word = " ".join([l if l in guessed else "_" for l in word])
    word_label.config(text=display_word)
    lives_label.config(text=f"Lives ❤️: {lives}")
    drawing_label.config(text=hangman_stages[6 - lives])


def guess(letter):
    global lives, score

    if letter in guessed:
        return

    guessed.append(letter)

    if letter not in word:
        lives -= 1

    update_display()

    if all(l in guessed for l in word):
        score += 10
        result_label.config(text=f"🎉 You Won! Score: {score}", fg="#4caf50")
        disable_buttons()

    elif lives == 0:
        result_label.config(text=f"💀 Lost! Word: {word}", fg="red")
        disable_buttons()


def disable_buttons():
    for b in buttons:
        b.config(state="disabled")


def enable_buttons():
    for b in buttons:
        b.config(state="normal")


def set_easy():
    global current_words
    current_words = easy_words
    start_game()


def set_medium():
    global current_words
    current_words = medium_words
    start_game()


def set_hard():
    global current_words
    current_words = hard_words
    start_game()


# UI
root = tk.Tk()
root.title("Hangman Next Level - Harini")
root.geometry("520x650")
root.configure(bg="#121212")

title = tk.Label(root, text="🎮 Hangman Next Level", font=("Segoe UI", 20, "bold"), bg="#121212", fg="#6c63ff")
title.pack(pady=10)

difficulty_frame = tk.Frame(root, bg="#121212")
difficulty_frame.pack()

tk.Button(difficulty_frame, text="Easy", command=set_easy, bg="#4caf50", fg="white").pack(side="left", padx=5)
tk.Button(difficulty_frame, text="Medium", command=set_medium, bg="#ff9800", fg="white").pack(side="left", padx=5)
tk.Button(difficulty_frame, text="Hard", command=set_hard, bg="#f44336", fg="white").pack(side="left", padx=5)

drawing_label = tk.Label(root, font=("Courier", 12), bg="#121212", fg="white")
drawing_label.pack()

word_label = tk.Label(root, font=("Segoe UI", 26, "bold"), bg="#121212", fg="#ffd54f")
word_label.pack(pady=10)

lives_label = tk.Label(root, font=("Segoe UI", 14, "bold"), bg="#121212", fg="#ff4081")
lives_label.pack()

frame = tk.Frame(root, bg="#121212")
frame.pack(pady=15)

buttons = []
for i, letter in enumerate("abcdefghijklmnopqrstuvwxyz"):
    b = tk.Button(frame, text=letter, width=4, bg="#6c63ff", fg="white",
                  command=lambda l=letter: guess(l))
    b.grid(row=i//7, column=i%7, padx=3, pady=3)
    buttons.append(b)

result_label = tk.Label(root, font=("Segoe UI", 16, "bold"), bg="#121212")
result_label.pack(pady=10)

tk.Button(root, text="🔁 Restart", command=start_game, bg="#ff4081", fg="white").pack()

start_game()
root.mainloop()
