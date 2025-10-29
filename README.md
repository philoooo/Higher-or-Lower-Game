<h1 align="center"> Higher Vs. Lower </h1>

This minigame involves some knowledge on celebrities figures and social media. The game is simple. The players have to guess whether each person has a higher or lower follower count than previous person generated.

```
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
```

Test Case displaying user experience from my editor:
```
    __  ___       __             
   / / / (_)___ _/ /_  ___  _____
  / /_/ / / __ `/ __ \/ _ \/ ___/
 / __  / / /_/ / / / /  __/ /    
/_/ ///_/\__, /_/ /_/\___/_/     
   / /  /____/_      _____  _____
  / /   / __ \ | /| / / _ \/ ___/
 / /___/ /_/ / |/ |/ /  __/ /    
/_____/\____/|__/|__/\___/_/     

Compare A: Camila Cabello, a Musician from Cuba

 _    __    
| |  / /____
| | / / ___/
| |/ (__  ) 
|___/____(_)

Against B: Vin Diesel, a Actor from United States
Who has more followers? Type 'A' or 'B': b






















    __  ___       __             
   / / / (_)___ _/ /_  ___  _____
  / /_/ / / __ `/ __ \/ _ \/ ___/
 / __  / / /_/ / / / /  __/ /    
/_/ ///_/\__, /_/ /_/\___/_/     
   / /  /____/_      _____  _____
  / /   / __ \ | /| / / _ \/ ___/
 / /___/ /_/ / |/ |/ /  __/ /    
/_____/\____/|__/|__/\___/_/     

You're right! Current score: 1
Compare A: Vin Diesel, a Actor from United States

 _    __    
| |  / /____
| | / / ___/
| |/ (__  ) 
|___/____(_)

Against B: Maluma, a Musician from Colombia
Who has more followers? Type 'A' or 'B': a






















    __  ___       __             
   / / / (_)___ _/ /_  ___  _____
  / /_/ / / __ `/ __ \/ _ \/ ___/
 / __  / / /_/ / / / /  __/ /    
/_/ ///_/\__, /_/ /_/\___/_/     
   / /  /____/_      _____  _____
  / /   / __ \ | /| / / _ \/ ___/
 / /___/ /_/ / |/ |/ /  __/ /    
/_____/\____/|__/|__/\___/_/     

You're right! Current score: 2
Compare A: Maluma, a Musician from Colombia

 _    __    
| |  / /____
| | / / ___/
| |/ (__  ) 
|___/____(_)

Against B: Katy Perry, a Musician from United States
Who has more followers? Type 'A' or 'B': b






















    __  ___       __             
   / / / (_)___ _/ /_  ___  _____
  / /_/ / / __ `/ __ \/ _ \/ ___/
 / __  / / /_/ / / / /  __/ /    
/_/ ///_/\__, /_/ /_/\___/_/     
   / /  /____/_      _____  _____
  / /   / __ \ | /| / / _ \/ ___/
 / /___/ /_/ / |/ |/ /  __/ /    
/_____/\____/|__/|__/\___/_/     

You're right! Current score: 3
Compare A: Katy Perry, a Musician from United States

 _    __    
| |  / /____
| | / / ___/
| |/ (__  ) 
|___/____(_)

Against B: Demi Lovato, a Musician and actress from United States
Who has more followers? Type 'A' or 'B': a






















    __  ___       __             
   / / / (_)___ _/ /_  ___  _____
  / /_/ / / __ `/ __ \/ _ \/ ___/
 / __  / / /_/ / / / /  __/ /    
/_/ ///_/\__, /_/ /_/\___/_/     
   / /  /____/_      _____  _____
  / /   / __ \ | /| / / _ \/ ___/
 / /___/ /_/ / |/ |/ /  __/ /    
/_____/\____/|__/|__/\___/_/     

You're right! Current score: 4
Compare A: Demi Lovato, a Musician and actress from United States

 _    __    
| |  / /____
| | / / ___/
| |/ (__  ) 
|___/____(_)

Against B: Nike, a Sportswear multinational from United States
Who has more followers? Type 'A' or 'B': a






















    __  ___       __             
   / / / (_)___ _/ /_  ___  _____
  / /_/ / / __ `/ __ \/ _ \/ ___/
 / __  / / /_/ / / / /  __/ /    
/_/ ///_/\__, /_/ /_/\___/_/     
   / /  /____/_      _____  _____
  / /   / __ \ | /| / / _ \/ ___/
 / /___/ /_/ / |/ |/ /  __/ /    
/_____/\____/|__/|__/\___/_/     

Sorry, that's wrong. Final score: 4
```
