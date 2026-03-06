# 🎮 Game Glitch Investigator: The Impossible Guesser

## 🚨 The Situation

You asked an AI to build a simple "Number Guessing Game" using Streamlit.
It wrote the code, ran away, and now the game is unplayable. 

- You can't win.
- The hints lie to you.
- The secret number seems to have commitment issues.

## 🛠️ Setup

1. Install dependencies: `pip install -r requirements.txt`
2. Run the broken app: `python -m streamlit run app.py`

## 🕵️‍♂️ Your Mission

1. **Play the game.** Open the "Developer Debug Info" tab in the app to see the secret number. Try to win.
2. **Find the State Bug.** Why does the secret number change every time you click "Submit"? Ask ChatGPT: *"How do I keep a variable from resetting in Streamlit when I click a button?"*
3. **Fix the Logic.** The hints ("Higher/Lower") are wrong. Fix them.
4. **Refactor & Test.** - Move the logic into `logic_utils.py`.
   - Run `pytest` in your terminal.
   - Keep fixing until all tests pass!

## 📝 Document Your Experience

**Game Purpose:**
A Streamlit-based number guessing game where the player tries to guess a randomly generated secret number within a limited number of attempts. The game provides Higher/Lower hints after each guess and tracks a score across attempts.

**Bugs Found:**

1. **No input range validation** — The game accepted negative numbers and values outside the valid range (e.g., 1–100) as legitimate guesses, and still returned a hint as if the guess was valid.
2. **Off-by-one in attempt counter** — `st.session_state.attempts` was initialized to `1` instead of `0`, causing the player to run out of guesses one turn earlier than the display indicated.
3. **New Game button didn't fully reset state** — Clicking "New Game" reset the attempt count and secret number but left `status = "lost"`, so the game immediately halted again on the next load.
4. **Inverted Higher/Lower hints** — `check_guess` returned "Go HIGHER!" when the guess was too high, and "Go LOWER!" when it was too low — the opposite of correct.
5. **Secret cast to string on even attempts** — Every even attempt, the secret number was silently converted to a string before comparison, causing lexicographic comparisons (e.g., `"9" > "50"` evaluates to `True`) and producing wrong outcomes.

**Fixes Applied:**

1. Added a bounds check in `app.py` after `parse_guess` to reject guesses outside `low`–`high` with a clear error message.
2. Changed `st.session_state.attempts` initialization from `1` to `0`.
3. Added `st.session_state.status = "playing"` and `st.session_state.history = []` to the New Game reset block.
4. Swapped the return messages in `check_guess` in `logic_utils.py` so hints correctly reflect direction.
5. Removed the int-to-string cast logic entirely — `check_guess` now always receives the integer secret.
6. Refactored all game logic (`get_range_for_difficulty`, `parse_guess`, `check_guess`, `update_score`) out of `app.py` into `logic_utils.py` and added targeted pytest cases to cover the fixed bugs.

## 📸 Demo

- [ ] [Insert a screenshot of your fixed, winning game here]

## 🚀 Stretch Features

- [ ] [If you choose to complete Challenge 4, insert a screenshot of your Enhanced Game UI here]
