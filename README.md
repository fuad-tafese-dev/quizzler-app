# Quizzler App

This is a true-or-false quiz app with a simple window, built in Python with Tkinter. I made it while learning how to connect a GUI to an API.

The questions come from the Open Trivia Database API (`data.py` fetches 10 true/false questions). The app shows one question at a time on a card, with a tick button for True and a cross button for False. The card flashes green if I am right and red if I am wrong, and my score updates at the top.

The code is split into small files: `question_model.py`, `quiz_brain.py` for the quiz logic, and `ui.py` for the window. Splitting it like this helped me understand how the parts of a small app talk to each other.

## How to run it

You need Python and an internet connection for the questions:

```
pip install requests
python main.py
```

Keep the `images` folder next to the Python files, since the buttons use those pictures.

Fuad Tafese — github.com/fuad-tafese-dev
