# 💭 Reflection: Game Glitch Investigator

Answer each question in 3 to 5 sentences. Be specific and honest about what actually happened while you worked. This is about your process, not trying to sound perfect.

## 1. What was broken when you started?


## 1. What was broken when you started?

When I initially attempted to launch the game, an indentation error prevented the application from running successfully. After correcting the indentation, I was able to access the game and investigate its functionality. I discovered that the New Game button failed to reset the game's status after winning. Additionally, the previous guess history remained visible after starting a new game. These issues negatively affected the functionality and reliability of the application.

**Bug Reproduction Log**

| Input | Expected Behavior | Actual Behavior | Console Output / Error |
|-------|-------------------|-----------------|------------------------|
| Launch Streamlit application | Game launches successfully | Application fails to launch | IndentationError at line 134 |
| Click New Game after winning | Game status resets to playing | Game remains in won status | You already won. Start a new game to play again. |
| Click New Game after submitting guesses | Previous guess history is cleared | History still contains [15] | No console error observed |

---


## 2. How did you use AI as a teammate?

I used ChatGPT to identify errors, understand programming logic, refactor functions, and generate automated tests. One correct suggestion was fixing the indentation error in app.py, which I verified by successfully launching the Streamlit application. However, restoring the original New Game conditional statement did not resolve all the session state problems, so I did not retain it as the final solution. Instead, I implemented a more comprehensive reset function that cleared the previous history, attempts, score, and game status. I verified this solution by manually playing the game and confirming that the New Game button worked correctly.

---

## 3. Debugging and testing your fixes

I determined whether a bug was fixed by comparing the expected behavior with the actual behavior of the application. Initially, all three automated tests failed because the functions in logic_utils.py were not implemented. After refactoring the game logic, all three original tests passed successfully. ChatGPT helped me develop 18 additional automated tests covering input validation, hint accuracy, difficulty ranges, scoring, and edge cases. Ultimately, all 21 automated tests passed in 0.03 seconds, while manual gameplay testing verified the session state repairs.

---

## 4. What did you learn about Streamlit and state?

I learned that Streamlit reruns a Python script whenever a user interacts with elements such as buttons, text fields, and dropdown menus. Session state allows the application to remember important information between these reruns. For example, the guessing game uses session state to preserve the secret number, score, attempts, and guess history. Without properly managing session state, the application could retain outdated information or unexpectedly reset important values during gameplay.

---

## 5. Looking ahead: your developer habits

One development habit I intend to incorporate into future projects is conducting automated and manual tests before considering a programming task complete. Next time I work with AI, I will provide more specific prompts and carefully examine its suggestions before implementing them. I will also use Git to review modifications and maintain a clear record of my development process. This project changed my perspective by demonstrating that AI-generated code can contain significant errors despite appearing functional. Human judgment, critical thinking, and thorough testing remain essential when developing reliable software.
