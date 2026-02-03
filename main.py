import random


print("Welcome to number guessing game. \nyou have 7 chances to guess.let's start.")
lower = int(input('Enter lower end of range:'))
upper = int(input('Enter upper end of range:'))

print(f'you only have 7 chances to guess numbwer between {lower} and {upper} .')
num = random.randint(lower, upper+1)

ch = 7 # chances
gc = 0 # guess counter

while gc < ch:
    gc += 1
    guess = int(input('Guess the number: '))
    
    if guess == num :
        print('You guessed correctly.🎉you gussed it in {gc} attempts.')
        break

    elif gc >= ch:
        print(f'sorry! The number was {num}.Better luck next time.')
        
    elif guess < num:
        print('Try again ! you guessed too low.')
    
    elif guess > num:
        print('Try again ! you guessed too high.')

