import tkinter as tk
from tkinter import ttk
import random

# =====================================
# HANGMAN GAME - CATEGORY BASED GUI
# =====================================

categories = {
    "Fruits": {
        "apple": "A fruit that can be red or green.",
        "mango": "King of fruits.",
        "banana": "A long yellow fruit.",
        "orange": "A citrus fruit.",
        "grapes": "A fruit that grows in bunches."
    },

    "Animals": {
        "tiger": "A wild animal with black stripes.",
        "lion": "King of the jungle.",
        "elephant": "The largest land animal.",
        "rabbit": "An animal with long ears.",
        "monkey": "An animal that climbs trees."
    },

    "Cities": {
        "lahore": "A famous city of Pakistan.",
        "karachi": "The largest city of Pakistan.",
        "islamabad": "The capital of Pakistan.",
        "london": "The capital of England.",
        "paris": "A famous city in France."
    },

    "Countries": {
        "pakistan": "A country in South Asia.",
        "turkey": "A country between Europe and Asia.",
        "china": "A country in East Asia.",
        "japan": "Land of the Rising Sun.",
        "canada": "A country in North America."
    },

    "Technology": {
        "python": "A popular programming language.",
        "computer": "An electronic calculating machine.",
        "keyboard": "Used to type letters.",
        "internet": "A worldwide network.",
        "software": "Programs used by computers."
    }
}


# =====================================
# MAIN WINDOW
# =====================================

root = tk.Tk()
root.title("Hangman Game")
root.state("zoomed")
root.minsize(850, 600)
root.configure(bg="#17152A")
root.resizable(True, True)


# =====================================
# COLORS
# =====================================

BG = "#17152A"
CARD = "#272344"
PURPLE = "#7C3AED"
WHITE = "#FFFFFF"
LIGHT = "#C4B5FD"
GREEN = "#34D399"
RED = "#F87171"


# =====================================
# GAME VARIABLES
# =====================================

secret_word = ""
hint_text = ""
guessed_letters = []
wrong_attempts = 0
max_attempts = 6
score = 0
game_over = True
hint_used = False
active_category = "Fruits"


# =====================================
# HEADER
# =====================================

header = tk.Frame(root, bg=BG)
header.pack(pady=5)

title = tk.Label(
    header,
    text="HANGMAN GAME",
    font=("Arial", 27, "bold"),
    bg=BG,
    fg=LIGHT
)
title.pack()

subtitle = tk.Label(
    header,
    text="GUESS THE HIDDEN WORD!",
    font=("Arial", 10),
    bg=BG,
    fg=WHITE
)
subtitle.pack(pady=2)


# =====================================
# CATEGORY AND DIFFICULTY
# =====================================

settings = tk.Frame(root, bg=BG)
settings.pack(pady=5)

tk.Label(
    settings,
    text="Category:",
    bg=BG,
    fg=WHITE,
    font=("Arial", 12, "bold")
).grid(row=0, column=0, padx=10)

category_box = ttk.Combobox(
    settings,
    values=list(categories.keys()),
    state="readonly",
    width=17,
    font=("Arial", 11)
)
category_box.set("Fruits")
category_box.grid(row=0, column=1, padx=10)

tk.Label(
    settings,
    text="Difficulty:",
    bg=BG,
    fg=WHITE,
    font=("Arial", 12, "bold")
).grid(row=0, column=2, padx=10)

difficulty_box = ttk.Combobox(
    settings,
    values=["Easy", "Medium", "Hard"],
    state="readonly",
    width=12,
    font=("Arial", 11)
)
difficulty_box.set("Medium")
difficulty_box.grid(row=0, column=3, padx=10)


# =====================================
# WORD DISPLAY CARD
# =====================================

word_card = tk.Frame(
    root,
    bg=CARD,
    padx=14,
    pady=8
)
word_card.pack(fill="x", padx=35, pady=6)

tk.Label(
    word_card,
    text="GUESS THE WORD",
    font=("Arial", 12, "bold"),
    bg=CARD,
    fg=LIGHT
).pack()

word_label = tk.Label(
    word_card,
    text="_ _ _ _ _",
    font=("Arial", 25, "bold"),
    bg=CARD,
    fg=WHITE
)
word_label.pack(pady=5)

hint_label = tk.Label(
    word_card,
    text="Hint: Start a new game to see your hint.",
    font=("Arial", 11),
    bg=CARD,
    fg=LIGHT
)
hint_label.pack()

ai_label = tk.Label(
    word_card,
    text="AI Assistant: Ready to analyze possible words.",
    font=("Arial", 10, "bold"),
    bg=CARD,
    fg=GREEN
)
ai_label.pack(pady=3)


# =====================================
# HANGMAN DRAWING AREA
# =====================================

hangman_canvas = tk.Canvas(
    word_card,
    width=190,
    height=105,
    bg=CARD,
    highlightthickness=0
)
hangman_canvas.pack(pady=2)


# =====================================
# SCORE AND ATTEMPTS
# =====================================

info_frame = tk.Frame(root, bg=BG)
info_frame.pack(pady=5)

attempt_label = tk.Label(
    info_frame,
    text="Attempts: 0 / 6",
    font=("Arial", 12, "bold"),
    bg=CARD,
    fg=WHITE,
    width=18,
    padx=10,
    pady=7
)
attempt_label.grid(row=0, column=0, padx=10)

score_label = tk.Label(
    info_frame,
    text="Score: 0",
    font=("Arial", 12, "bold"),
    bg=CARD,
    fg=WHITE,
    width=18,
    padx=10,
    pady=7
)
score_label.grid(row=0, column=1, padx=10)

status_label = tk.Label(
    info_frame,
    text="Status: Waiting",
    font=("Arial", 12, "bold"),
    bg=CARD,
    fg=GREEN,
    width=18,
    padx=10,
    pady=7
)
status_label.grid(row=0, column=2, padx=10)


# =====================================
# USED LETTERS
# =====================================

used_label = tk.Label(
    root,
    text="Used Letters: None",
    font=("Arial", 11),
    bg=BG,
    fg=LIGHT
)
used_label.pack(pady=3)


# =====================================
# LETTER INPUT
# =====================================

input_frame = tk.Frame(root, bg=BG)
input_frame.pack(pady=5)

tk.Label(
    input_frame,
    text="Enter a Letter:",
    font=("Arial", 12, "bold"),
    bg=BG,
    fg=WHITE
).grid(row=0, column=0, padx=10)

letter_entry = tk.Entry(
    input_frame,
    font=("Arial", 16),
    width=8,
    justify="center",
    bg=CARD,
    fg=WHITE,
    insertbackground=WHITE
)
letter_entry.grid(row=0, column=1, padx=10)


# =====================================
# GAME FUNCTIONS
# =====================================

def draw_hangman():

    hangman_canvas.delete("all")

    # Draw the gallows
    hangman_canvas.create_line(
        25, 92, 165, 92,
        fill=LIGHT,
        width=4
    )

    hangman_canvas.create_line(
        55, 92, 55, 8,
        fill=LIGHT,
        width=4
    )

    hangman_canvas.create_line(
        55, 8, 130, 8,
        fill=LIGHT,
        width=4
    )

    hangman_canvas.create_line(
        130, 8, 130, 20,
        fill=LIGHT,
        width=3
    )

    # Reveal six body parts gradually
    parts = [

        lambda: hangman_canvas.create_oval(
            112, 20, 148, 48,
            outline=RED,
            width=3
        ),

        lambda: hangman_canvas.create_line(
            130, 48, 130, 70,
            fill=RED,
            width=3
        ),

        lambda: hangman_canvas.create_line(
            130, 54, 108, 66,
            fill=RED,
            width=3
        ),

        lambda: hangman_canvas.create_line(
            130, 54, 152, 66,
            fill=RED,
            width=3
        ),

        lambda: hangman_canvas.create_line(
            130, 70, 110, 88,
            fill=RED,
            width=3
        ),

        lambda: hangman_canvas.create_line(
            130, 70, 150, 88,
            fill=RED,
            width=3
        )
    ]

    visible_parts = min(
        6,
        (wrong_attempts * 6 + max_attempts - 1) // max_attempts
    ) if wrong_attempts else 0

    for part in parts[:visible_parts]:
        part()


def update_display():

    display = ""

    for letter in secret_word:

        if letter in guessed_letters:
            display += letter.upper() + " "
        else:
            display += "_ "

    word_label.config(text=display)

    used_label.config(
        text="Used Letters: " +
        (", ".join(guessed_letters).upper()
         if guessed_letters else "None")
    )

    attempt_label.config(
        text=f"Attempts: {wrong_attempts} / {max_attempts}"
    )

    score_label.config(text=f"Score: {score}")

    draw_hangman()


def start_game():

    global secret_word, hint_text
    global guessed_letters, wrong_attempts
    global max_attempts, game_over, hint_used
    global active_category

    selected_category = category_box.get()
    active_category = selected_category

    selected_difficulty = difficulty_box.get()

    # Difficulty settings
    if selected_difficulty == "Easy":
        max_attempts = 8

    elif selected_difficulty == "Medium":
        max_attempts = 6

    else:
        max_attempts = 4

    # Select random word
    word_list = list(categories[selected_category].keys())

    secret_word = random.choice(word_list)

    hint_text = categories[selected_category][secret_word]

    # Reset game
    guessed_letters = []
    wrong_attempts = 0
    game_over = False
    hint_used = False

    letter_entry.config(state="normal")
    guess_button.config(state="normal")
    hint_button.config(state="normal")
    ai_button.config(state="normal")

    ai_label.config(
        text="AI Assistant: Ready to analyze possible words."
    )

    status_label.config(
        text="Status: Playing",
        fg=GREEN
    )

    hint_label.config(
        text="Hint: Click Get Hint when needed."
    )

    update_display()

    letter_entry.delete(0, tk.END)
    letter_entry.focus()


def check_guess():

    global wrong_attempts, score, game_over

    if game_over:

        status_label.config(
            text="Start a new game first!",
            fg=RED
        )
        return

    guess = letter_entry.get().lower().strip()

    letter_entry.delete(0, tk.END)

    # Input validation
    if len(guess) != 1 or not guess.isalpha():

        status_label.config(
            text="Enter one letter!",
            fg=RED
        )
        return

    # Repeated letter check
    if guess in guessed_letters:

        status_label.config(
            text="Already guessed!",
            fg=RED
        )
        return

    guessed_letters.append(guess)

    if guess in secret_word:

        score += 10

        status_label.config(
            text="Correct Guess!",
            fg=GREEN
        )

    else:

        wrong_attempts += 1

        status_label.config(
            text="Wrong Guess!",
            fg=RED
        )

    update_display()

    # Check winning condition
    if all(letter in guessed_letters for letter in secret_word):

        score += 50
        game_over = True

        word_label.config(text=secret_word.upper())

        status_label.config(
            text="YOU WIN!",
            fg=GREEN
        )

        finish_game()

    # Check losing condition
    elif wrong_attempts >= max_attempts:

        game_over = True

        word_label.config(text=secret_word.upper())

        status_label.config(
            text="GAME OVER!",
            fg=RED
        )

        finish_game()

    else:
        letter_entry.focus()


def get_hint():

    global wrong_attempts, hint_used

    if game_over:

        status_label.config(
            text="Start a new game first!",
            fg=RED
        )
        return

    if hint_used:

        status_label.config(
            text="Hint already used!",
            fg=RED
        )
        return

    hint_label.config(text="Hint: " + hint_text)

    hint_used = True
    wrong_attempts += 1

    status_label.config(
        text="Hint used! One chance lost.",
        fg=LIGHT
    )

    update_display()

    if wrong_attempts >= max_attempts:

        game_over = True

        word_label.config(text=secret_word.upper())

        status_label.config(
            text="GAME OVER!",
            fg=RED
        )

        finish_game()


def ai_guess():

    # AI chooses a useful letter by analyzing possible words

    if game_over:

        status_label.config(
            text="Start a new game first!",
            fg=RED
        )
        return

    selected_category = active_category

    displayed_pattern = word_label.cget("text").replace(" ", "")

    # Find possible words
    possible_words = []

    for word in categories[selected_category].keys():

        if len(word) != len(displayed_pattern):
            continue

        matches_pattern = True

        for index, shown_letter in enumerate(displayed_pattern):

            if shown_letter != "_":

                if word[index] != shown_letter.lower():

                    matches_pattern = False
                    break

            else:

                if word[index] in guessed_letters:

                    matches_pattern = False
                    break

        if matches_pattern:
            possible_words.append(word)

    # Count letter frequency
    letter_scores = {}

    for word in possible_words:

        for letter in set(word):

            if letter not in guessed_letters:

                letter_scores[letter] = (
                    letter_scores.get(letter, 0) + 1
                )

    if not letter_scores:

        ai_label.config(
            text="AI Assistant: No useful letter is left to suggest."
        )
        return

    # Choose the most frequent letter
    best_letter = max(
        letter_scores,
        key=letter_scores.get
    )

    ai_label.config(
        text=f"AI Assistant: Analyzed {len(possible_words)} "
             f"possible words. My best guess is '{best_letter.upper()}'."
    )

    # AI makes the selected guess
    letter_entry.delete(0, tk.END)
    letter_entry.insert(0, best_letter)

    check_guess()


def finish_game():

    letter_entry.config(state="disabled")
    guess_button.config(state="disabled")
    hint_button.config(state="disabled")
    ai_button.config(state="disabled")

    update_display()


# =====================================
# BUTTONS
# =====================================

button_frame = tk.Frame(root, bg=BG)
button_frame.pack(pady=5)

guess_button = tk.Button(
    button_frame,
    text="GUESS",
    command=check_guess,
    bg=PURPLE,
    fg=WHITE,
    font=("Arial", 11, "bold"),
    width=13,
    padx=10,
    pady=5,
    relief="flat",
    cursor="hand2"
)
guess_button.grid(row=0, column=0, padx=10)

hint_button = tk.Button(
    button_frame,
    text="GET HINT",
    command=get_hint,
    bg="#51417A",
    fg=WHITE,
    font=("Arial", 11, "bold"),
    width=13,
    padx=10,
    pady=5,
    relief="flat",
    cursor="hand2"
)
hint_button.grid(row=0, column=1, padx=10)

new_button = tk.Button(
    button_frame,
    text="NEW GAME",
    command=start_game,
    bg="#51417A",
    fg=WHITE,
    font=("Arial", 11, "bold"),
    width=13,
    padx=10,
    pady=5,
    relief="flat",
    cursor="hand2"
)
new_button.grid(row=0, column=2, padx=10)

ai_button = tk.Button(
    button_frame,
    text="AI GUESS",
    command=ai_guess,
    bg=GREEN,
    fg="#17152A",
    font=("Arial", 11, "bold"),
    width=11,
    padx=8,
    pady=5,
    relief="flat",
    cursor="hand2"
)
ai_button.grid(row=0, column=3, padx=10)


# =====================================
# ENTER KEY
# =====================================

letter_entry.bind(
    "<Return>",
    lambda event: check_guess()
)


# =====================================
# START GAME
# =====================================

start_game()

root.mainloop()