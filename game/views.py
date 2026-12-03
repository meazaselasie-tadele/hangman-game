from django.shortcuts import render
from game.logic import create_game, get_display_word, make_guess, is_valid_guess


def game_view(request):
    hangman_game = request.session.get("hangman_game")

    if hangman_game is None:
        hangman_game = create_game()
        request.session["hangman_game"] = hangman_game

    if request.method == "POST":
        action = request.POST.get("action")
        if action == "new_game":
            hangman_game = create_game()
            request.session["hangman_game"] = hangman_game
        elif action == "guess":
            if hangman_game["status"] == "playing":
                letter = request.POST.get("letter", "").strip()
                if is_valid_guess(letter):
                    make_guess(hangman_game, letter)
                    request.session["hangman_game"] = hangman_game

    display_word = get_display_word(
        hangman_game["word"],
        hangman_game["guessed_letters"],
    )

    context = {
        "game": hangman_game,
        "display_word": display_word,
    }

    return render(request, "game/game.html", context)
