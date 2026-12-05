
# Game Glitch Investigator

## Project Overview

Game Glitch Investigator is an interactive number-guessing
game built using Python and Streamlit. The purpose of this
project was to investigate, identify, and repair bugs in
an AI-generated application through human oversight,
AI collaboration, and automated testing.

## Technologies Used

- Python
- Streamlit
- Pytest
- ChatGPT
- Git and GitHub

## Bugs Identified and Fixed

| Bug | Solution |
|-----|----------|
| Indentation error | Corrected the New Game conditional block. |
| Game status not resetting | Implemented a complete session state reset. |
| Previous guess history remaining | Cleared history when starting a new game. |
| Incorrect numerical comparisons | Removed unnecessary string conversions. |
| Inconsistent scoring | Applied consistent penalties for incorrect guesses. |
| Invalid input consuming attempts | Validated input before counting attempts. |
| Incorrect difficulty range | Used the selected difficulty to determine the range. |
| Decimal input being truncated | Restricted input to whole numbers. |

## Project Structure

- app.py: Streamlit interface and session state management.
- logic_utils.py: Refactored game logic and utility functions.
- tests/test_game_logic.py: Automated test suite.
- reflection.md: Project reflection and debugging experience.
- ai_interactions.md: Documentation for stretch feature SF7.
- requirements.txt: Project dependencies.

## Installation and Setup

Clone the repository:

```bash
git clone https://github.com/richiee2/ai110-module1show-gameglitchinvestigator-starter.git

cd ai110-module1show-gameglitchinvestigator-starter
```

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Launch the application:

```bash
python -m streamlit run app.py
```

## Demo Walkthrough

1. Launch the Streamlit application.
2. Select Easy, Normal, or Hard difficulty.
3. Enter a whole number within the displayed range.
4. Submit the guess and review the directional hint.
5. Continue guessing until you win or run out of attempts.
6. Click New Game to reset the game.
7. Expand Developer Debug Info to inspect the session state.

## Automated Testing

Run the automated test suite:

```bash
python -m pytest -v
```

### Actual Test Results

```text
collected 21 items

test_winning_guess PASSED
test_guess_too_high PASSED
test_guess_too_low PASSED
test_high_guess_hint PASSED
test_low_guess_hint PASSED
test_valid_guess PASSED
test_empty_guess PASSED
test_whitespace_guess PASSED
test_invalid_text PASSED
test_decimal_guess PASSED
test_none_guess PASSED
test_negative_guess PASSED
test_extremely_large_guess PASSED
test_easy_range PASSED
test_normal_range PASSED
test_hard_range PASSED
test_first_attempt_win_score PASSED
test_high_guess_penalty PASSED
test_even_attempt_penalty PASSED
test_low_guess_penalty PASSED
test_minimum_winning_points PASSED

=============== 21 passed in 0.03s ===============
```

### Testing Summary

| Metric | Before Repairs | After Repairs |
|--------|----------------|---------------|
| Total automated tests | 3 | 21 |
| Passed | 0 | 21 |
| Failed | 3 | 0 |
| Success rate | 0% | 100% |

## Stretch Feature: Test Generation (SF7)

ChatGPT assisted in generating 18 additional automated
tests covering input validation, edge cases, hint accuracy,
difficulty ranges, and scoring consistency.

All 21 automated tests passed successfully.

## AI Collaboration

ChatGPT assisted with debugging, refactoring, identifying
session state issues, and generating automated tests.
All changes were implemented and tested manually by the
developer.

## Limitations

The automated tests primarily verify the utility functions.
Streamlit session state and interface behavior were verified
through manual gameplay testing.

## Conclusion

This project demonstrated the importance of human oversight,
systematic debugging, automated testing, and responsible AI
collaboration when developing reliable software.

## Author

Richard Bowes-Edwards

CodePath AI110
