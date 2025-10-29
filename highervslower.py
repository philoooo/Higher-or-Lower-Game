import art
from game_data import data
import random


def format_account(account):
    """Takes account data and returns the printable format"""
    name = account['name']
    description = account["description"]
    country = account["country"]
    return f"{name}, a {description} from {country}"

def check_answer(user_guess, a_followers, b_followers):
    """Take user's guess and the follower counts and returns if they got it right"""
    if a_followers > b_followers:
        return user_guess == 'a'
    else:
        return user_guess == 'b'

print(art.logo)
score = 0
game_should_continue = True
account_b = random.choice(data)

while game_should_continue:
    account_a = account_b
    account_b = random.choice(data)

    if account_a == account_b:
        account_b = random.choice(data)

    print(f"Compare A: {format_account(account_a)}")
    print(art.vs)
    print(f"Against B: {format_account(account_b)}")

    guess = (input("Who has more followers? Type 'A' or 'B': ")).lower()


    # Clear the screen
    print("\n" * 20)
    print(art.logo)

    # Gets the follower count of each account
    a_follower_count = account_a["follower_count"]
    b_follower_count = account_b["follower_count"]
    # Checks if the user is correct
    is_correct = check_answer(guess, a_follower_count, b_follower_count)

    # Give user feedback on their guess & score keeping
    if is_correct:
        score += 1
        print(f"You're right! Current score: {score}")

    else:
        print(f"Sorry, that's wrong. Final score: {score}")
        game_should_continue = False

