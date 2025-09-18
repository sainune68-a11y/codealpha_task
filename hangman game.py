import random

# 1. List of predefined words
words = ["apple", "mango", "grape", "peach", "melon"]

# 2. Randomly choose a word
word = random.choice(words)

# 3. Create a list of underscores for hidden word
hidden_word = ["_"] * len(word)

# 4. Number of wrong guesses allowed
chances = 6

# 5. Keep track of guessed letters
guessed_letters = []

print("🎮 Welcome to Hangman Game!")
print("Guess the word, one letter at a time.")
print("You have 6 chances.\n")

# 6. Game loop
while chances > 0 and "_" in hidden_word:
    print("Word: ", " ".join(hidden_word))
    print("Guessed letters: ", guessed_letters)
    guess = input("Enter a letter: ").lower()

    if guess in guessed_letters:
        print("⚠️ You already guessed that letter. Try again.\n")
        continue

    guessed_letters.append(guess)

    if guess in word:
        print("✅ Correct guess!\n")
        # Reveal the guessed letter in the hidden_word
        for i in range(len(word)):
            if word[i] == guess:
                hidden_word[i] = guess
    else:
        chances -= 1
        print(f"❌ Wrong guess! Chances left: {chances}\n")

# 7. Check Win or Lose
if "_" not in hidden_word:
    print("🎉 Congratulations! You guessed the word:", word)
else:
    print("💀 Game Over! The word was:", word)
