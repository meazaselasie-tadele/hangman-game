# Hangman Game

A browser-based Hangman word-guessing game built with Python and Django. Players try to discover a randomly selected hidden word by guessing one letter at a time while avoiding incorrect guesses.

## Features

- Random word selection from a predefined word list
- Hidden-word display that reveals correctly guessed letters
- Six attempts per game
- Visual Hangman illustration that updates after incorrect guesses
- Tracking of guessed letters
- Duplicate-guess prevention
- Input validation for single alphabetic characters
- Win and loss detection
- New Game option to restart after a round
- Django sessions to maintain game state
- Responsive interface for desktop and mobile screens

## Technologies Used

- Python
- Django
- SQLite
- HTML
- CSS
- Django Templates
- Django Sessions

## Project Structure

```text
hangman-game/
|-- config/
|   |-- settings.py
|   |-- urls.py
|-- game/
|   |-- static/
|   |   |-- game/
|   |       |-- style.css
|   |-- templates/
|   |   |-- game/
|   |       |-- game.html
|   |-- logic.py
|   |-- tests.py
|   |-- urls.py
|   |-- views.py
|-- .env.example
|-- .gitignore
|-- manage.py
|-- requirements.txt
|-- README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/meazaselasie-tadele/hangman-game.git
cd hangman-game
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

**Windows PowerShell:**

```powershell
.venv\Scripts\Activate.ps1
```

**Linux/macOS:**

```bash
source .venv/bin/activate
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file in the project root using `.env.example` as a reference.

Add your own Django secret key and set:

```env
SECRET_KEY=your-secret-key
DEBUG=True
```

### 6. Apply database migrations

```bash
python manage.py migrate
```

### 7. Start the development server

```bash
python manage.py runserver
```

Open http://127.0.0.1:8000/ in your browser to play.

## Running Tests

Run the automated test suite with:

```bash
python manage.py test
```

## Game Rules

1. A random word is selected at the beginning of each game.
2. Guess one letter at a time.
3. Correct guesses reveal the matching letters.
4. Incorrect guesses reduce the remaining attempts.
5. Repeated guesses do not count as additional attempts.
6. Reveal the entire word to win.
7. Run out of attempts and the game ends.
8. Click **Start a new Game** to start another round.

## Project Scope

This project focuses on Django fundamentals, server-side game logic, session management, input validation, and automated testing. It does not require user registration or a database model for storing individual games.

---

**Developed as a Python and Django learning project.**