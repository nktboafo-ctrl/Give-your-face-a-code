# Grade Checker

**Live app:** https://nktboafo-ctrl.github.io/Give-your-face-a-code/

A simple program that takes scores for three courses (MATH121, CS111 and FDE 1), shows the letter grade and pass or fail for each one, then shows the average and an overall verdict.

- **Part 1:** `main.py` – the program in Python, run in the terminal.
- **Part 2:** `index.html` – a web page frontend (HTML, CSS and JavaScript) that follows the same rules, published with GitHub Pages.

---

## How to use

**Web app:** open the live link, type a score from 0 to 100 into each box, and click **Check Grades**.

**Python version:** run `python main.py` and type each score when asked.

## Grading rules

| Score | Grade | Result |
|---|---|---|
| 80 – 100 | A | Pass |
| 70 – 79.9 | B | Pass |
| 60 – 69.9 | C | Pass |
| 50 – 59.9 | D | Pass |
| below 50 | F | Fail |

**Average** = (score 1 + score 2 + score 3) ÷ 3

**Verdict:**
- All three scores are 50 or above → *"You passed all three courses. Well done!"*
- Not all passed, but the average is 50 or above → *"Your average is a pass, but you failed at least one course."*
- Average below 50 → *"Overall fail. Your average is below 50."*

---

## Test table

| # | Input (MATH121, CS111, FDE 1) | Expected outcome | Result |
|---|---|---|---|
| 1 | 85, 72, 45 | A Pass, B Pass, F Fail. Average 67.33. "Your average is a pass, but you failed at least one course." | Same on both |
| 2 | 90, 80, 70 | A Pass, A Pass, B Pass. Average 80. "You passed all three courses." | Same on both |
| 3 | 50, 50, 50 | D Pass ×3. Average 50. "You passed all three courses." | Same on both |
| 4 | (blank), 72, 45 | Message asking for all three scores | App shows the message; Python crashes |
| 5 | 150, -5, 50 | Scores outside 0–100 should be rejected | Not rejected on either: 150 gets an A |

---

## Reflection

**1. Which parts of your Python code are in the app, and which changed?**

The calculations and conditions are the same: grade boundaries, pass mark of 50, average and verdicts. What changed is input and output: `input()` became text boxes, `print()` became text in the results area, and `round()` became `toFixed(2)`. The app also checks for empty boxes.

**2. Did the app ever give a different answer from your Python?**

No. Grades and verdicts matched when I ran the same test inputs on both. The only differences were display (85.0 vs 85) and bad input: Python crashes on an empty box, while the app shows a message.

**3. What did the AI add that you didn't ask for?**

It added the empty-box check, which was useful, and `min`/`max` on the boxes, which don't actually stop 150 being typed. When I asked for dark blue text on black, it kept a white box in the middle so the text could be read.

**4. Who could use this app, and what would you change first?**

First-year students taking these three courses. I would reject scores outside 0–100, let users enter their own course names, and use the real university grading scale and credit hours.
