# Project name

Word Guessing Game in Python
The game begins by randomly choosing a word from a predefined list and hiding its characters. The player then guesses letters one at a time, with correct guesses revealing matching characters and incorrect guesses reducing the available attempts. The game ends when the word is fully revealed or all chances are exhausted.

Create a list of words and randomly select one.
Initialize variables to store guessed characters and remaining attempts.
Display the word using underscores for unguessed characters.
Accept a character from the user.
Check whether the character exists in the word.
Continue until the word is guessed or all attempts are exhausted.
Display the result.

## 1.Output

```
What is your name? Kevin
Good Luck! Kevin

Guess the characters 
_ _ _ _ _ _ _  
Guess a character: a
Wrong 
You have 11 more guesses
_ _ _ _ _ _ _  
Guess a character: g

g _ _ _ _
Guess a character: e

g e e _ _
Guess a character: k

g e e k _
Guess a character: s

g e e k s
You Win
The word is: geeks
## Run

```bash
python3 main.py
python3 -m unittest -v
```

## What I learned

- 
