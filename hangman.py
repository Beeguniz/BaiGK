import random
import time
from datetime import datetime

# Word list
WORD_LIST = ['python', 'apple', 'river', 'computer', 'programming', 'hangman', 'game', 'challenge']

def display_word(word, guessed_letters):
    """Display the word with guessed letters revealed"""
    display = ''
    for letter in word:
        if letter in guessed_letters:
            display += letter + ' '
        else:
            display += '_ '
    return display.strip()

def play_game():
    """Main game loop"""
    print("=" * 50)
    print("Welcome to Mini Hangman!")
    print("=" * 50)
    
    # Select a random word
    secret_word = random.choice(WORD_LIST).lower()
    guessed_letters = set()
    wrong_guesses = set()
    max_wrong = 5
    
    # Start time
    start_time = time.time()
    
    print(f"\nThe secret word has {len(secret_word)} letters.")
    print(f"You have {max_wrong} wrong guesses allowed.\n")
    
    # Game loop
    while True:
        # Display current state
        print(f"Word: {display_word(secret_word, guessed_letters)}")
        print(f"Wrong guesses: {', '.join(sorted(wrong_guesses)) if wrong_guesses else 'None'}")
        print(f"Remaining wrong attempts: {max_wrong - len(wrong_guesses)}")
        print()
        
        # Check if player won
        if all(letter in guessed_letters for letter in secret_word):
            end_time = time.time()
            elapsed_time = round(end_time - start_time, 2)
            remaining_attempts = max_wrong - len(wrong_guesses)
            
            print("🎉 Congratulations! You won!")
            print(f"The word was: {secret_word}")
            print(f"Time taken: {elapsed_time} seconds")
            print(f"Remaining wrong attempts: {remaining_attempts}")
            
            # Save result to file
            save_result(secret_word, "WON", elapsed_time, remaining_attempts)
            break
        
        # Check if player lost
        if len(wrong_guesses) >= max_wrong:
            end_time = time.time()
            elapsed_time = round(end_time - start_time, 2)
            
            print("😢 Game Over! You lost!")
            print(f"The word was: {secret_word}")
            print(f"Time taken: {elapsed_time} seconds")
            
            # Save result to file
            save_result(secret_word, "LOST", elapsed_time, 0)
            break
        
        # Get player guess
        guess = input("Guess a letter: ").lower()
        
        # Validate input
        if len(guess) != 1 or not guess.isalpha():
            print("❌ Please enter a single letter!\n")
            continue
        
        if guess in guessed_letters or guess in wrong_guesses:
            print("⚠️  You already guessed that letter!\n")
            continue
        
        # Check if guess is correct
        if guess in secret_word:
            guessed_letters.add(guess)
            print(f"✅ Correct! The letter '{guess}' is in the word.\n")
        else:
            wrong_guesses.add(guess)
            print(f"❌ Wrong! The letter '{guess}' is not in the word.\n")

def save_result(word, status, elapsed_time, remaining_attempts):
    """Save game result to file"""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    with open('game_results.txt', 'a', encoding='utf-8') as file:
        file.write(f"Timestamp: {timestamp}\n")
        file.write(f"Word: {word}\n")
        file.write(f"Status: {status}\n")
        file.write(f"Time taken: {elapsed_time} seconds\n")
        file.write(f"Remaining attempts: {remaining_attempts}\n")
        file.write("-" * 50 + "\n")
    
    print("✓ Game result saved to 'game_results.txt'")

def main():
    """Main function"""
    while True:
        play_game()
        
        play_again = input("\nDo you want to play again? (yes/no): ").lower()
        if play_again not in ['yes', 'y']:
            print("Thanks for playing! Goodbye!")
            break
        print()

if __name__ == "__main__":
    main()
