import random

WORDS = [
    # Animals
    "ELEPHANT",
    "GIRAFFE",
    "DOLPHIN",
    "PENGUIN",
    "BUTTERFLY",
    "KANGAROO",
    "CROCODILE",
    # Nature
    "MOUNTAIN",
    "RAINBOW",
    "WATERFALL",
    "FOREST",
    "THUNDER",
    "SUNSHINE",
    "OCEAN",
    # Food
    "CHOCOLATE",
    "SANDWICH",
    "PINEAPPLE",
    "AVOCADO",
    "POPCORN",
    "STRAWBERRY",
    # Countries
    "ETHIOPIA",
    "BRAZIL",
    "CANADA",
    "JAPAN",
    "AUSTRALIA",
    "GERMANY",
    # Everyday objects
    "UMBRELLA",
    "BACKPACK",
    "MIRROR",
    "CALENDAR",
    "NOTEBOOK",
    "TELESCOPE",
    # Technology
    "KEYBOARD",
    "COMPUTER",
    "INTERNET",
    "DATABASE",
    "PYTHON",
    "ROBOT",
    "HEADPHONES",
]

MAX_LIVES = 6


def choose_word():
    return random.choice(WORDS)


def create_game():
    game = {
        "word": choose_word(),
        "guessed_letters": [],
        "remaining_lives": MAX_LIVES,
        "status": "playing",
    }
    return game


def get_display_word(word, guessed_letters):
    display_letters = [letter if letter in guessed_letters else "_" for letter in word]
    display_word = " ".join(display_letters)
    return display_word


def make_guess(game, letter):
    if game["status"] != "playing":
        return
    letter=letter.upper()
    if letter in game["guessed_letters"]:
        return
    game["guessed_letters"].append(letter)
    if letter not in game["word"]:
        game["remaining_lives"] -= 1
    if all(letter in game["guessed_letters"] for letter in game["word"]):
        game["status"] = "won"
    if game["remaining_lives"] == 0:
        game["status"] = "lost"

def is_valid_guess(letter):
    if len(letter) == 1 and letter.isalpha():
        return True
    else:
        return False
