
def get_range_for_difficulty(difficulty: str):
    """Return the inclusive number range for each difficulty."""
    ranges = {
        "Easy": (1, 20),
        "Normal": (1, 100),
        "Hard": (1, 50),
    }
    return ranges.get(difficulty, (1, 100))


def parse_guess(raw: str):
    """Validate and convert user input into an integer."""
    if raw is None or not str(raw).strip():
        return False, None, "Enter a guess."

    try:
        value = int(str(raw).strip())
    except ValueError:
        return False, None, "Enter a valid whole number."

    return True, value, None


# FIX: Refactored guessing logic with ChatGPT assistance.
# Removed unsafe string comparisons.
def check_guess(guess, secret):
    """Compare an integer guess against the secret number."""
    if guess == secret:
        return "Win"

    if guess > secret:
        return "Too High"

    return "Too Low"


def get_hint(outcome: str):
    """Return a hint that matches the guessing outcome."""
    hints = {
        "Win": "🎉 Correct!",
        "Too High": "📈 Go LOWER!",
        "Too Low": "📉 Go HIGHER!",
    }
    return hints.get(outcome, "")


# FIX: Make scoring consistent for incorrect guesses.
def update_score(current_score: int, outcome: str, attempt_number: int):
    """Award points for winning and penalize incorrect guesses."""
    if outcome == "Win":
        points = max(10, 100 - 10 * attempt_number)
        return current_score + points

    if outcome in ("Too High", "Too Low"):
        return current_score - 5

    return current_score
