# Hangman

Use Python 3.10–3.12 on Windows. Extract the entire archive to a writable folder. Open PowerShell in the folder containing main.py.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m unittest
.\.venv\Scripts\python.exe main.py
```

## Project guide

- main.py configures high DPI, logging and unexpected error alerts.
- core/game_engine.py handles rounds, shuffled bags, scores and candidate coverage.
- core/storage.py validates and replaces data files, preserving malformed originals with a .broken extension when possible.
- data/words.json stores lowercase words and clues. Use Manage Words to add words of 1–16 English letters and hints of up to 160 characters.
- data/stats.json stores completed rounds, streaks, the best single-round score and preferences.
- ui/main_window.py controls the board, shortcuts, timer and summary.
- ui/dialogs.py handles vocabulary and history.
- ui/hangman_widget.py paints the animated figure.
- ui/styles.py defines both themes.
- The two __init__.py files mark Python packages.
- requirements.txt pins PyQt5. test_game.py checks game rules and recovery.

## Rules and verification

- Try Easy, Medium and Hard. Confirm 8, 6 and 4 attempts. Cancel a mid-round change and verify progress stays intact.
- Use the mouse and keyboard. H takes a hint. Shift+H guesses H. Check that repeats have no effect.
- Correct guesses earn 10, 20, then 30 points each until a miss or hint. Winning adds 50. Score includes the current round and all completed rounds this session. Restarting discards unfinished points. Consecutive wins carry across sessions.
- Suggest highlights a key. AI Guess plays it. Percentages show the fraction of matching words containing each letter before the move.
- Take a hint with one attempt left. Confirm one loss, full reveal and disabled controls. Press Enter to replay.
- Enable Hard 60s and let time expire. The countdown stays visible even when the elapsed timer is hidden. Dialog time counts toward the limit.
- Add a category and word. Restart to verify persistence and check Stats & History, theme and sound. Sound uses the system beep and may be silent depending on OS settings.
- Test malformed JSON only in a spare copy. Verify that the game restores defaults.

## VS Code

Open the repository folder, install the recommended Python extensions and select the .venv interpreter with Python: Select Interpreter. Press F5 to launch Run Hangman. The old Hangman_GUI_Final.py shortcut also starts the new app. Local stats are generated on first launch and excluded from Git. Changes to data/words.json are shared if committed.
