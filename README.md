# Hangman Desktop Game

A word-guessing game built with Python and PyQt5. Choose a category, uncover the hidden word one letter at a time, and try to solve it before you run out of attempts. Play at your own pace, race a 60-second clock, or ask the built-in assistant which letter to try next.

![Hangman in the Slate theme showing a correct guess, remaining attempts, score and on-screen keyboard](docs/gameplay.png)

## Clone and run in VS Code

Install [Git](https://git-scm.com/downloads), [Python](https://www.python.org/downloads/) (3.12 recommended), and [VS Code](https://code.visualstudio.com/). The game uses PyQt5 5.15.11, which the commands below install in a project-specific virtual environment.

### 1. Clone the repository once

In VS Code, open **Terminal → New Terminal** in the folder where you want to store the project. Run these commands to create a new project folder and open it in VS Code.

```sh
git clone https://github.com/widhazahid/Hangman-Game-Desktop-application-python.git
cd Hangman-Game-Desktop-application-python
code .
```

If your terminal doesn't recognize `code`, use **File → Open Folder** and select `Hangman-Game-Desktop-application-python`. If you already cloned the repository, open your existing folder and skip this step.

### 2. Install dependencies and start the game

In the project window, open **Terminal → New Terminal** again. Make sure you can see `main.py` and `requirements.txt` in the Explorer. Use the commands for your operating system.

**Windows PowerShell**

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py
```

If you have Python 3.10 or 3.11, replace `-3.12` with your installed version. If the Python launcher is unavailable, try `python -m venv .venv`.

**macOS or Linux**

```bash
python3 -m venv .venv
./.venv/bin/python -m pip install -r requirements.txt
./.venv/bin/python main.py
```

For later sessions, run only the last command for your operating system. You can also install the recommended Python extensions, use **Python: Select Interpreter** in the Command Palette to select `.venv`, and press **F5** to launch **Run Hangman**.

### Update an existing copy

Save your work and commit or stash any local edits first. From the project folder on the `main` branch, run the following command to update existing files and bring in new ones.

```sh
git pull --ff-only origin main
```

If `requirements.txt` changed, rerun the dependency installation command before starting the game.

## How to play

Choose **Fruits**, **Animals**, **Cities**, **Countries**, or **Technology**. The game starts with 25 words and clues. Each category cycles through its words before repeating them.

| Difficulty | Attempts | Time limit |
| --- | ---: | --- |
| Easy | 8 | None |
| Medium | 6 | None |
| Hard | 4 | Optional 60-second challenge |

A correct guess reveals every occurrence of that letter. A wrong guess costs one attempt and adds to the animated drawing. The on-screen keyboard tracks your guesses. Repeated guesses cost nothing.

| Control | Action |
| --- | --- |
| Click a letter or type it | Guess a letter |
| H or **Hint** | Reveal the clue once per round for one attempt. Using your last attempt ends the round. |
| Shift+H or the on-screen H | Guess the letter H |
| **Suggest** | Highlight the assistant's recommended letter without playing it |
| **AI Guess** | Submit the recommended letter immediately |
| **New Game** | Start another round |
| Enter after a round | Play again |

### Scoring and streaks

Consecutive correct guesses earn 10, then 20, then 30 points per guess. A miss or hint resets the combo. Solving the word adds 50 points. For example, solving **APPLE** with A, P, L and E earns **140 points** because one P guess reveals both positions.

The score tracks points for the current session. **Stats & History** shows completed rounds, win rate, best round score, current and best win streaks, and results by category.

### How the assistant works

The solver runs locally. It filters the selected category by word length, revealed positions and previous misses. It then ranks unused letters by how many remaining words contain them. If three of four possible words contain E, the assistant shows **E 75%**. Each word counts once, even when the letter appears twice.

### Custom words and preferences

- Open **Manage Words** to choose or create a category. Enter a word of 1–16 English letters and a hint of up to 160 characters.
- Choose **Slate** or **Ocean**, toggle sound, or show the elapsed timer. On Hard, the optional countdown stays visible and continues while dialogs are open.
- The board scrolls on smaller screens. At the end of a round, the summary shows the word, clue, points and elapsed time.

## Project guide

| Path | Purpose |
| --- | --- |
| [main.py](main.py) | Starts Qt, configures display scaling and handles unexpected errors |
| [Hangman_GUI_Final.py](Hangman_GUI_Final.py) | Keeps the original launcher working |
| [core/game_engine.py](core/game_engine.py) | Word selection, guesses, scoring, streaks and assistant logic |
| [core/storage.py](core/storage.py) | JSON validation, saving and recovery |
| [data/words.json](data/words.json) | Built-in and custom words with their hints |
| [ui/main_window.py](ui/main_window.py) | Game board, keyboard, timer and round summary |
| [ui/hangman_widget.py](ui/hangman_widget.py) | Animated drawing using QPainter |
| [ui/dialogs.py](ui/dialogs.py) | Word editor and statistics |
| [ui/styles.py](ui/styles.py) | Themes and widget styles |
| [test_game.py](test_game.py) and [test_layout.py](test_layout.py) | Gameplay, storage and interface tests |

The game creates `data/stats.json` locally for history and preferences. Git ignores this file. Custom words go into the tracked `data/words.json` file, so review changes before sharing them. If a data file is missing or invalid, the game restores defaults and tries to preserve malformed data with a `.broken` extension.

## Run the tests

From the project folder, use the same virtual environment you created above.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe -m unittest
```

**macOS or Linux**

```bash
./.venv/bin/python -m unittest
```
