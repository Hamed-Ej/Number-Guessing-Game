# Number Guessing Game (Python)

A simple terminal-based number guessing game. You pick a range, and the program gives you 7 chances to guess the randomly selected number.

## Features
- Choose your own lower and upper bounds
- 7 attempts to guess the number
- Hints after each guess (too low / too high)

## Requirements
- Python 3.8+ (any recent Python 3 should work)

## How to Run
```bash
python main.py
```

## How to Play
1. Enter the lower end of the range.
2. Enter the upper end of the range.
3. Guess the number within 7 attempts.
4. The game will tell you if your guess is too low or too high.

## Example
```text
Welcome to number guessing game.
you have 7 chances to guess.let's start.
Enter lower end of range: 1
Enter upper end of range: 20
you only have 7 chances to guess numbwer between 1 and 20 .
Guess the number: 10
Try again ! you guessed too low.
Guess the number: 15
You guessed correctly.🎉you gussed it in 2 attempts.
```

## Project Structure
```
.
└── main.py
```

## Notes
- The secret number is randomly chosen within your range.
- You have exactly 7 attempts each game.

## License
MIT
