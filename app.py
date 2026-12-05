
import random
import streamlit as st

from logic_utils import (
    get_range_for_difficulty,
    parse_guess,
    check_guess,
    get_hint,
    update_score,
)

st.set_page_config(
    page_title="Glitchy Guesser",
    page_icon="🎮",
)

st.title("🎮 Game Glitch Investigator")
st.caption("A repaired and tested number guessing game.")

st.sidebar.header("Settings")

difficulty = st.sidebar.selectbox(
    "Difficulty",
    ["Easy", "Normal", "Hard"],
    index=1,
)

attempt_limit_map = {
    "Easy": 6,
    "Normal": 8,
    "Hard": 5,
}

attempt_limit = attempt_limit_map[difficulty]
low, high = get_range_for_difficulty(difficulty)

st.sidebar.caption(f"Range: {low} to {high}")
st.sidebar.caption(f"Attempts allowed: {attempt_limit}")


# FIX: ChatGPT helped identify missing session state resets.
def reset_game():
    """Initialize a new game using the selected difficulty."""
    st.session_state.secret = random.randint(low, high)
    st.session_state.attempts = 0
    st.session_state.score = 0
    st.session_state.status = "playing"
    st.session_state.history = []
    st.session_state.difficulty = difficulty


# FIX: Reset the game when difficulty changes.
if (
    "secret" not in st.session_state
    or st.session_state.get("difficulty") != difficulty
):
    reset_game()

st.subheader("Make a guess")

raw_guess = st.text_input(
    "Enter your guess:",
    key=f"guess_input_{difficulty}",
)

col1, col2, col3 = st.columns(3)

with col1:
    submit = st.button("Submit Guess 🚀")

with col2:
    new_game = st.button("New Game 🔁")

with col3:
    show_hint = st.checkbox("Show hint", value=True)

if new_game:
    reset_game()
    st.success("New game started.")

elif submit:
    if st.session_state.status != "playing":
        st.warning("Start a new game to play again.")

    else:
        ok, guess_int, err = parse_guess(raw_guess)

        # FIX: Validate input before consuming an attempt.
        if not ok:
            st.error(err)

        elif not low <= guess_int <= high:
            st.error(
                f"Enter a number between {low} and {high}."
            )

        else:
            st.session_state.attempts += 1
            st.session_state.history.append(guess_int)

            # FIX: Keep the secret number as an integer.
            outcome = check_guess(
                guess_int,
                st.session_state.secret,
            )

            if show_hint:
                st.warning(get_hint(outcome))

            st.session_state.score = update_score(
                current_score=st.session_state.score,
                outcome=outcome,
                attempt_number=st.session_state.attempts,
            )

            if outcome == "Win":
                st.session_state.status = "won"
                st.balloons()

            elif st.session_state.attempts >= attempt_limit:
                st.session_state.status = "lost"

st.info(
    f"Guess a number between {low} and {high}. "
    f"Attempts left: "
    f"{attempt_limit - st.session_state.attempts}"
)

if st.session_state.status == "won":
    st.success(
        f"You won! The secret was "
        f"{st.session_state.secret}. "
        f"Final score: {st.session_state.score}"
    )

elif st.session_state.status == "lost":
    st.error(
        f"Out of attempts! The secret was "
        f"{st.session_state.secret}. "
        f"Score: {st.session_state.score}"
    )

with st.expander("Developer Debug Info"):
    st.write("Secret:", st.session_state.secret)
    st.write("Attempts:", st.session_state.attempts)
    st.write("Score:", st.session_state.score)
    st.write("Difficulty:", difficulty)
    st.write("History:", st.session_state.history)
    st.write("Status:", st.session_state.status)

st.divider()
st.caption("Repaired through AI collaboration and human testing.")
