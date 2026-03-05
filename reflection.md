# 💭 Reflection: Game Glitch Investigator

Answer each question in 3 to 5 sentences. Be specific and honest about what actually happened while you worked. This is about your process, not trying to sound perfect.

## 1. What was broken when you started?

- What did the game look like the first time you ran it? it looked like it's working and nothing is failing. but there is bugs
- List at least two concrete bugs you noticed at the start  
  (for example: "the secret number kept changing" or "the hints were backwards").
  The app is not working. in three ways. 1) it not respecitng input from user and saying low or high. it just responding wrongly. how it should work if the user number is less then secret number then and it shoudl too low and the oppsoe above and to high. if you put the number secret number, it works well. but rest of it's not as expected 2) the new name button is not reseting the history and attempt. like it's reseting the secret and nothing else. properly, the new button should reset the secreret and history and attempt to back to deatul. 3) The AI debug history shows taht first entry will not be conside and get ingored and become wierd and onece you add secon and thir it will start workkng as epxet. idea so first entry should save 0: <user input>and so on.

---

## 2. How did you use AI as a teammate?

- Which AI tools did you use on this project (for example: ChatGPT, Gemini, Copilot)? - No Id id not use
- Give one example of an AI suggestion that was correct (including what the AI suggested and how you verified the result).
  - no did not use it. since I was copilate inside the IDE, i was able solve it. wihtout gettin AI teammates
- Give one example of an AI suggestion that was incorrect or misleading (including what the AI suggested and how you verified the result).
  - no did not use it. since I was copilate inside the IDE, i was able solve it. wihtout gettin AI teammates so no used the

---

## 3. Debugging and testing your fixes

- How did you decide whether a bug was really fixed?
  - two ways. I test my self and run the py test to check the on FIXME break on the app.py which was moved into the
- Describe at least one test you ran (manual or using pytest)  
   and what it showed you about your code.
  I mostly run high/low;
  def test_check_guess_win():
  outcome, message = check_guess(50, 50)
  assert outcome == "Win"
  assert message == "Correct!"

def test_check_guess_too_high():
outcome, message = check_guess(60, 50)
assert outcome == "Too High"
assert message == "Go LOWER!"

def test_check_guess_too_low():
outcome, message = check_guess(40, 50)
assert outcome == "Too Low"
assert message == "Go HIGHER!"

- Did AI help you design or understand any tests? How?
  - helped to understanding the testing.

---

## 4. What did you learn about Streamlit and state?

- In your own words, explain why the secret number kept changing in the original app.
  - The streamlit run again everytime so not saving the sessions so it's resetting as new  
     start again.
- How would you explain Streamlit "reruns" and session state to a friend who has never used Streamlit?
  - So the memory swapping like rerunning the the app and no rerun.
- What change did you make that finally gave the game a stable secret number?
  - so we made this game like rerun all the time so make sure it will not generate again on rerun in sesson_state

---

## 5. Looking ahead: your developer habits

- What is one habit or strategy from this project that you want to reuse in future labs or projects?
  - This could be a testing habit, a prompting strategy, or a way you used Git.
  - Testing and using session to solve one problem at the time.
- What is one thing you would do differently next time you work with AI on a coding task?
  - trust but verify and make it work with staff.
- In one or two sentences, describe how this project changed the way you think about AI generated code.
  - AI gen is powerful tool if used properly. soo make it count
