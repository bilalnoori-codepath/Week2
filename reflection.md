# 💭 Reflection: Game Glitch Investigator

Answer each question in 3 to 5 sentences. Be specific and honest about what actually happened while you worked. This is about your process, not trying to sound perfect.

## 1. What was broken when you started?

Bug 1:
- Expected: Guesses to be between 0 and 100
- Actual: It took negative numbers as guesses and still said go lower

Bug 2:
- Expected: Seven Guesses
- Actual: Ran out of guesses after 6 even tho it showed one left

Bug 3:
- Expected: To be allowed to play a new game after pressing the new game button
- Actual: The "new game" button does not fully reset the state of the game, it reset guesses but it still says game over



---

## 2. How did you use AI as a teammate?

- I used claude code for this project
- It suggested that the hint messages where inverted. I checked it by playing the game and doing the opposite of what the hint message saud. If it said go lower I would go higher and if it said go higher I went lower.
- Surprisingly there was not a single wrong suggestion recieved from claude.

---

## 3. Debugging and testing your fixes

- How did you decide whether a bug was really fixed? By replicating the actions that it took to get the bug and also trying different ways to get the same bug.
- Describe at least one test you ran (manual or using pytest)  
  and what it showed you about your code.    I ran a few manual tests, one being that the right hint message was being recieved, it showed me that the original hint messages were inverted.
- Did AI help you design or understand any tests? Yes, it helped me design test, I provided what I would like to test and what the actual outcome should be and it wrote code that tested the functions in different ways.

---

## 4. What did you learn about Streamlit and state?

- In your own words, explain why the secret number kept changing in the original app.
- How would you explain Streamlit "reruns" and session state to a friend who has never used Streamlit?
- What change did you make that finally gave the game a stable secret number?

---

## 5. Looking ahead: your developer habits

- What is one habit or strategy from this project that you want to reuse in future labs or projects?
  - This could be a testing habit, a prompting strategy, or a way you used Git.
- What is one thing you would do differently next time you work with AI on a coding task?
- In one or two sentences, describe how this project changed the way you think about AI generated code.
