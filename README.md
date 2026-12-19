# 100 Days of Python

Projects I built while working through Dr. Angela Yu's *100 Days of Code: The Complete Python Pro Bootcamp*. They run from simple command-line games up to object-oriented games with graphics built on Python's `turtle` module.

Everything here uses only the Python standard library, so there's nothing to install.

## Projects

| Project | What it does | Concepts |
| --- | --- | --- |
| [Snake Game](snake-game) | Classic snake: eat food, grow longer, avoid the walls and your own tail | OOP with classes and inheritance, game loop, keyboard events, collision detection |
| [Turtle Race](turtle-race) | Bet on one of six coloured turtles, then watch them race across the screen | Multiple object instances, randomness, GUI input dialogs |
| [Hirst Spot Painting](hirst-spot-painting) | Generates a dot painting in the style of Damien Hirst from an extracted colour palette | Turtle graphics, nested loops, RGB colours |
| [Higher or Lower](higher-or-lower) | Guess which of two well-known accounts has more followers; keep going to build a streak | Dictionaries, functions with return values, game state |
| [Hangman](hangman) | Guess the hidden word one letter at a time before you run out of lives | Loops, string building, modules, ASCII art |
| [Caesar Cipher](caesar-cipher) | Encode and decode messages by shifting letters, with a restart loop | Functions with keyword arguments, modulo arithmetic |
| [Calculator](calculator) | Chains calculations and keeps a running result | Functions stored in a dictionary, nested loops |
| [Number Guessing Game](number-guessing-game) | Guess a number from 1 to 100 with easy or hard difficulty | Scope, functions, conditionals |
| [Coffee Machine](coffee-machine) | Simulates a coffee machine: takes orders, checks stock, processes coins and gives change | Nested dictionaries, global state, modular functions |
| [Blind Auction](blind-auction) | Collects secret bids and announces the highest bidder | Dictionaries, loops |
| [Rock Paper Scissors](rock-paper-scissors) | Play against the computer, with a winner decided by modular arithmetic | Lists, randomness, input validation |
| [Password Generator](password-generator) | Builds a random password from the number of letters, numbers and symbols you choose | Loops, `random.shuffle`, string joining |

![Hirst spot painting output](hirst-spot-painting/screenshot.jpg)

## Running a project

```bash
git clone https://github.com/adityaitha/100-days-of-python.git
cd 100-days-of-python/snake-game
python main.py
```

Each project has its own folder with a `main.py`. The turtle-based projects open a window; the rest run in the terminal.
