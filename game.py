#guess comp V/s golu'se 
import random
def play_game():
         number = random.randint(1,100)
         attempts = 0


         while True:
            guess = int(input('Enter your number:'))

            attempts += 1 
            if guess < number:
               print("too low")
            elif guess>number:
               ptint('too high')
            else:
               print('Golu won')
               print(attempts)
               break
play_game()