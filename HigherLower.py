import random
from art import logo, vs
from data import data


print(logo)

def random_celebrities(score):
    """Picks random celebrities and does comparing ALL in ONE"""

    celebrity1 = random.choice(data)
    celebrity2 = random.choice(data)
    while celebrity1 == celebrity2:
        celebrity1 = random.choice(data)

    print(f"Compare A: {celebrity1["name"]}, a {celebrity1["description"]}, from {celebrity1["country"]}.")
    print(vs)
    print(f"Against B: {celebrity2["name"]}, a {celebrity2["description"]}, from {celebrity2["country"]}.")

    answer = input("Who has more followers? Type 'A' or 'B': ")

    if answer == "A" and celebrity1["follower_count"] > celebrity2["follower_count"]:
        score += 1
        print(f"That's correct. Your score is {score}.")
        random_celebrities(score)

    elif answer == "B" and celebrity2["follower_count"] > celebrity1["follower_count"]:
        score += 1
        print(f"That's correct. Your score is {score}.")
        random_celebrities(score)

    else:
        print(f"Sorry, that's wrong. Final score is {score}.")

random_celebrities(0)

