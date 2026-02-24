# Do not delete this line!
from wordle_helpers import select_random_word, print_color

# Do not change this function name!
def main():
    wordle = select_random_word()
    #print(wordle)  #testing

    def take_guess():
        guess = input("Enter a guess: ").lower() #accepts user input and changes it to lowercase

        while len(guess)!=5: #ensure user enters a 5 letter word
            guess = input("Enter a guess: ").lower()
        return guess

    def check_guess(guess):
        for i in range(5):
            if guess[i] == wordle[i]: #if the letter is in the correct position
                print_color(guess[i], "GREEN") 
            elif guess[i] in wordle: #if the letter is in the word but not the correct position
                print_color(guess[i], "YELLOW")
            else: #if the letter is not in the word
                print_color(guess[i], "BLACK")

        if guess == wordle: 
            print("\nYou guessed the word!")
            return True
        else:
            print()
            return False
        
    # Game loop for 6 attempts
    attempt = 0
    while attempt < 6:
        guess = take_guess()
        if check_guess(guess):
            break
        attempt += 1

    if attempt == 6:
        print(f"Sorry, the word was: {wordle}")

# Comment this out when submitting for tests!
main()
