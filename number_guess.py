import random

SCORES_FILE = "scores.txt"

def choose_difficulty():
    print("Choose a difficulty level:")
    print("1. Easy   (10 tries)")
    print("2. Medium (7 tries)")
    print("3. Hard   (5 tries)")

    while True:
        choice = input("Enter your choice (1-3): ").strip()

        if choice == "1":
            return 10
        elif choice == "2":
            return 7
        elif choice == "3":
            return 5
        else:
            print("Invalid choice. Please enter 1, 2, or 3.\n")

def get_hint(number):
    if number % 2 == 0:
        parity_hint = "The number is even."
    else:
        parity_hint = "The number is odd."

    divisor_hint = ""
    for d in range(2, 11):
        if number % d == 0:
            divisor_hint = " It is divisible by " + str(d) + "."
            break

    return "Hint: " + parity_hint + divisor_hint

def play_round(max_tries):
    secret_number = random.randint(1, 100)
    attempts_used = 0

    print("\nI'm thinking of a number between 1 and 100.")
    print("You have " + str(max_tries) + " tries. Good luck!\n")

    while attempts_used < max_tries:
        remaining = max_tries - attempts_used
        guess_text = input("Tries left: " + str(remaining) + ". Enter your guess: ").strip()

        if not guess_text.isdigit():
            print("Please enter a valid whole number.\n")
            continue

        guess = int(guess_text)

        if guess < 1 or guess > 100:
            print("Please guess a number between 1 and 100.\n")
            continue

        attempts_used += 1

        if guess == secret_number:
            print("\nCorrect! You guessed it in " + str(attempts_used) + " tries!\n")
            score = max_tries - attempts_used + 1
            return score

        elif guess < secret_number:
            print("Too Low!")
        else:
            print("Too High!")

        if attempts_used == 3:
            print(get_hint(secret_number))

        print()

    print("Out of tries! The number was: " + str(secret_number) + "\n")
    return 0

def save_score(username, score):
    file = open(SCORES_FILE, "a")
    file.write(username + "," + str(score) + "\n")
    file.close()

def load_scores():
    scores = []

    try:
        file = open(SCORES_FILE, "r")
    except FileNotFoundError:
        return scores

    for line in file:
        line = line.strip()
        if line == "":
            continue

        parts = line.split(",")
        if len(parts) != 2:
            continue

        name = parts[0]
        score_value = int(parts[1])
        scores.append([name, score_value])

    file.close()
    return scores

def show_leaderboard():
    scores = load_scores()

    if len(scores) == 0:
        print("No scores recorded yet.\n")
        return

    n = len(scores)
    for i in range(n):
        for j in range(n - 1 - i):
            if scores[j][1] < scores[j + 1][1]:
                temp = scores[j]
                scores[j] = scores[j + 1]
                scores[j + 1] = temp

    print("\n--- Leaderboard (Top Scores) ---")
    rank = 1
    top_count = 0
    for entry in scores:
        if top_count >= 5:
            break
        print(str(rank) + ". " + entry[0] + " - " + str(entry[1]) + " points")
        rank += 1
        top_count += 1
    print("---------------------------------\n")

print("---------------------------------")
print("   Welcome to Guess the Number!")
print("---------------------------------\n")

username = input("Enter your username: ").strip()
if username == "":
    username = "Player"

play_again = True

while play_again:
    tries_allowed = choose_difficulty()
    round_score = play_round(tries_allowed)

    if round_score > 0:
        print("Your score for this round: " + str(round_score))
        save_score(username, round_score)
    else:
        print("No score earned this round (score: 0).")
        save_score(username, 0)

    show_leaderboard()

    again = input("Play again? (y/n): ").strip().lower()
    if again != "y":
        play_again = False

print("Thanks for playing, " + username + "! Goodbye!")
