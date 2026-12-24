
words = []

print("Welcome to Word Chain Game!")
print("Enter 'quit' to stop the game.")
print("-----------------------------")

while True:
    word = input("Enter a word: ").lower()

    if word == "quit":
        print("Game Over!")
        break

    if not word.isalpha():
        print("Please enter a valid word!")
        continue

    if len(words) == 0:
        words.append(word)
        print("Good start!")
    else:
        last_word = words[-1]

        if word[0] == last_word[-1]:
            words.append(word)
            print("Correct! Good job!")
        else:
            print("Wrong! Your word must start with:", last_word[-1])

print("\nWords Chain:")
print(" -> ".join(words))

print("Total words:", len(words))
