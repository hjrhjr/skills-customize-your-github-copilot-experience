# 📘 Assignment: Games in Python

## 🎯 Objective

Practice using Python strings, loops, conditionals, and user input by building a playable Hangman word-guessing game.

## 📝 Tasks

### 🛠️ Build the Hangman Game

#### Description
Create a Hangman game that randomly chooses a word and lets the player reveal it one letter at a time. The player should continue guessing until they complete the word or run out of attempts.

#### Requirements
Completed program should:

- Store a predefined list of words and randomly select one for each game
- Accept a single-letter guess from the player
- Display the current progress using underscores for hidden letters (for example, `_ _ _ _`)
- Track guessed letters and the number of incorrect attempts remaining
- End the game when the player guesses the word or exhausts all attempts

### 🛠️ Add Clear Player Feedback

#### Description
Make the game easy and encouraging to play by showing useful messages throughout the game.

#### Requirements
Completed program should:

- Show the current word progress after each guess
- Tell the player how many incorrect attempts remain
- Display a clear win message when the word is completed
- Display a clear loss message and reveal the selected word when attempts are exhausted
- Prompt the player to try another letter when a previous guess is repeated
