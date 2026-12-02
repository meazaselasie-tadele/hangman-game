from django.test import TestCase
from unittest.mock import patch
from game.logic import (
    choose_word,
    create_game,
    get_display_word,
    make_guess,
    WORDS,
    MAX_LIVES,
)


class GameLogicTests(TestCase):
    # choose word test
    def test_choose_word(self):
        with patch("game.logic.random.choice") as mock_choice:
            mock_choice.return_value = "PYTHON"
            word = choose_word()
            self.assertEqual(word, "PYTHON")

    # create game test
    def test_create_game(self):
        game = create_game()
        self.assertIsInstance(game, dict)
        self.assertIn(game["word"], WORDS)
        self.assertEqual(game["guessed_letters"], [])
        self.assertEqual(game["remaining_lives"], MAX_LIVES)
        self.assertEqual(game["status"], "playing")

    # display word
    def test_get_display_word(self):
        word = "PYTHON"
        guessed_letters = ["P", "O"]
        display_word = get_display_word(word, guessed_letters)
        self.assertEqual(display_word, "P _ _ _ O _")

    # test correct guess
    def test_correct_guess(self):
        game = {
            "word": "PYTHON",
            "guessed_letters": [],
            "remaining_lives": MAX_LIVES,
            "status": "playing",
        }
        make_guess(game, "P")
        self.assertIn("P", game["guessed_letters"])
        self.assertEqual(game["remaining_lives"], MAX_LIVES)
        self.assertEqual(game["status"], "playing")

    # test incorrect guess
    def test_incorrect_guess(self):
        game = {
            "word": "PYTHON",
            "guessed_letters": [],
            "remaining_lives": MAX_LIVES,
            "status": "playing",
        }
        make_guess(game, "Z")
        self.assertIn("Z", game["guessed_letters"])
        self.assertEqual(game["remaining_lives"], MAX_LIVES - 1)
        self.assertEqual(game["status"], "playing")

    # test duplicte guess
    def test_duplicate_guess(self):
        game = {
            "word": "PYTHON",
            "guessed_letters": [],
            "remaining_lives": MAX_LIVES,
            "status": "playing",
        }
        make_guess(game, "Z")
        make_guess(game, "Z")
        self.assertEqual(game["guessed_letters"].count("Z"), 1)
        self.assertEqual(game["remaining_lives"], MAX_LIVES - 1)
        self.assertEqual(game["status"], "playing")

    # test win game
    def test_win_game(self):
        game = {
            "word": "PYTHON",
            "guessed_letters": [],
            "remaining_lives": MAX_LIVES,
            "status": "playing",
        }
        make_guess(game, "P")
        make_guess(game, "Y")
        make_guess(game, "T")
        make_guess(game, "H")
        make_guess(game, "O")
        make_guess(game, "N")
        self.assertEqual(game["status"], "won")

    # test lose game
    def test_lose_game(self):
        game = {
            "word": "PYTHON",
            "guessed_letters": [],
            "remaining_lives": MAX_LIVES,
            "status": "playing",
        }
        make_guess(game, "A")
        make_guess(game, "B")
        make_guess(game, "C")
        make_guess(game, "D")
        make_guess(game, "E")
        make_guess(game, "Z")
        self.assertEqual(game["remaining_lives"], 0)
        self.assertEqual(game["status"], "lost")

    # test guess after game over
    def test_guess_after_game_over(self):
        game = {
            "word": "PYTHON",
            "guessed_letters": ["A", "B", "C", "D", "E", "Z"],
            "remaining_lives": 0,
            "status": "lost",
        }
        make_guess(game, "P")
        self.assertNotIn("P", game["guessed_letters"])
        self.assertEqual(game["remaining_lives"], 0)
        self.assertEqual(game["status"], "lost")
