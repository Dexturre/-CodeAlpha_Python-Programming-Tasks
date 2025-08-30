import random

def display_hangman(incorrect_guesses):
    """Display the hangman progress based on incorrect guesses"""
    stages = [
        """
           -----
           |   |
           |
           |
           |
           |
        --------
        """,
        """
           -----
           |   |
           |   O
           |
           |
           |
        --------
        """,
        """
           -----
           |   |
           |   O
           |   |
           |
           |
        --------
        """,
        """
           -----
           |   |
           |   O
           |  /|
           |
           |
        --------
        """,
        """
           -----
           |   |
           |   O
           |  /|\\
           |
           |
        --------
        """,
        """
           -----
           |   |
           |   O
           |  /|\\
           |  /
           |
        --------
        """,
        """
           -----
           |   |
           |   O
           |  /|\\
           |  / \\
           |
        --------
        """
    ]
    return stages[incorrect_guesses]

def play_hangman():
    # Predefined list of 5 words
    words = ["python", "hangman", "computer", "program", "keyboard"]
    
    # Select a random word
    word = random.choice(words).upper()
    word_letters = set(word)
    alphabet = set('ABCDEFGHIJKLMNOPQRSTUVWXYZ')
    used_letters = set()
    correct_letters = set()
    incorrect_guesses = 0
    max_incorrect = 6
    
    print("Welcome to Hangman!")
    print(f"The word has {len(word)} letters.")
    print(display_hangman(incorrect_guesses))
    
    # Game loop
    while len(word_letters) > 0 and incorrect_guesses < max_incorrect:
        # Display current word state
        word_list = [letter if letter in correct_letters else '_' for letter in word]
        print("Current word: ", ' '.join(word_list))
        print(f"Used letters: ", ' '.join(sorted(used_letters)))
        print(f"Incorrect guesses left: {max_incorrect - incorrect_guesses}")
        
        # Get user input
        guess = input("Guess a letter: ").upper()
        
        # Validate input
        if len(guess) != 1:
            print("Please enter exactly one letter.")
            continue
            
        if guess not in alphabet:
            print("Please enter a valid letter (A-Z).")
            continue
            
        if guess in used_letters:
            print("You've already guessed that letter. Try again.")
            continue
            
        used_letters.add(guess)
        
        # Check if guess is correct
        if guess in word_letters:
            word_letters.remove(guess)
            correct_letters.add(guess)
            print("Good guess!")
        else:
            incorrect_guesses += 1
            print("Incorrect guess!")
            print(display_hangman(incorrect_guesses))
    
    # Game over - check win/lose condition
    if incorrect_guesses == max_incorrect:
        print(display_hangman(incorrect_guesses))
        print(f"Game over! You lost. The word was: {word}")
    else:
        print(f"Congratulations! You guessed the word: {word}")
    
    # Ask if player wants to play again
    play_again = input("Would you like to play again? (y/n): ").lower()
    if play_again == 'y':
        play_hangman()
    else:
        print("Thanks for playing!")

# Start the game
if __name__ == "__main__":
    play_hangman()
