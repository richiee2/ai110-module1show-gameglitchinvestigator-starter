
# AI Interactions Log

## Test Generation (SF7)

I used ChatGPT to generate 18 additional automated tests
to improve the reliability of the guessing game and
evaluate potential edge cases.

| Edge Case | Prompt Used | AI-Suggested Test | Did It Pass? | Your Reasoning |
|-----------|-------------|-------------------|--------------|----------------|
| Empty input | Generate tests for empty inputs. | test_empty_guess() | Yes | Ensures empty submissions are identified as invalid. |
| Whitespace input | Test inputs containing only spaces. | test_whitespace_guess() | Yes | Prevents whitespace from being accepted as a number. |
| Invalid text | Test non-numerical inputs. | test_invalid_text() | Yes | Ensures alphabetical characters are rejected. |
| Decimal numbers | Test decimal inputs such as 4.5. | test_decimal_guess() | Yes | Ensures only whole numbers are accepted. |
| Negative numbers | Test negative numerical inputs. | test_negative_guess() | Yes | Confirms negative numbers fall below the permitted range. |
| Extremely large numbers | Test unusually large numerical inputs. | test_extremely_large_guess() | Yes | Confirms large numbers exceed the permitted range. |
| Incorrect hints | Verify that guessing hints point in the correct direction. | test_high_guess_hint() and test_low_guess_hint() | Yes | Ensures players receive accurate guidance. |
| Inconsistent scoring | Test penalties on even-numbered attempts. | test_even_attempt_penalty() | Yes | Ensures incorrect guesses receive consistent penalties. |
| Minimum winning points | Test the minimum winning score. | test_minimum_winning_points() | Yes | Ensures winning points never fall below 10. |

### Test Results

Command executed:

    python -m pytest -v

Results:

    21 passed in 0.03s

### Human Verification

I reviewed the AI-generated tests, implemented them in
tests/test_game_logic.py, and executed the complete test
suite using pytest. All 21 automated tests passed.

The negative and extremely large number tests verified
parsing and range boundaries. Actual out-of-range
rejection is handled separately in app.py.

I also manually tested the Streamlit application to
verify gameplay functionality and session state repairs.
