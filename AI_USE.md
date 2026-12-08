# AI Use

**AI tool used:** Claude (by Anthropic), model Claude Opus 5.5
**Date used:** 8 December 2026
**Live app:** https://nktboafo-ctrl.github.io/Give-your-face-a-code/

This file records how I used AI in this assignment: what I asked for, what the AI produced, and what I checked or changed myself.

---

## Summary

| Part | What I asked Claude to do | What I did myself |
|---|---|---|
| Part 2: `index.html` | Build a web page frontend based on my `main.py` | Chose the type of frontend, uploaded my own `main.py`, tested the page |
| Publishing | Explain how to make the app a live link | Created the GitHub repository and turned on GitHub Pages |
| Styling | Change the colours to a black background with dark blue text | Decided on the colour scheme |

---

## Log of prompts


### 1. Building the frontend (Part 2)

![My prompt asking for a frontend](screenshots/prompt-frontend.png)

**My prompt:** "For part 2 of my assignment, I am to build a frontend for this program. I will supply you with the main.py file from part 1 which I have worked on. I want you to build me a simple frontend that supports the work I've done in part A." I attached my own `main.py`.

**What Claude did:** It asked which type of frontend I needed. I chose a web page (HTML/CSS/JS). It built `index.html` with three score boxes and a **Check Grades** button. The JavaScript copies the same grade boundaries, pass mark, average and verdicts as my Python. It also added a check for empty boxes and gave a table showing how each Python part maps to JavaScript.

### 2. Making it a live link

![My prompt asking about a live link](screenshots/prompt-live-link.png)

**My prompt:** "We're supposed to launch this as a live link as well, can you guide me towards that."

**What Claude did:** It gave step-by-step instructions for GitHub Pages and mentioned Netlify Drop as another option, warning that unclaimed Netlify Drop sites are deleted.

**What I did:** I created the GitHub repository, uploaded the files, turned on GitHub Pages and got the live link.

### 3. Changing the colours

![My prompt asking for a black background and dark blue text](screenshots/prompt-colours.png)

**My prompt:** "Improve the site by changing the background color to black and all other text should be of a contrasting dark blue color."

**What Claude did:** It made the page background black and all text dark blue. It **did not follow my request exactly**: it kept the middle box white, because dark blue text directly on black is hard to read. Because Pass and Fail were now the same colour, it underlined Fail so it still stands out.




## Problems found in the AI's work


- The input boxes have `min="0"` and `max="100"`, but these do not stop someone typing 150. Neither the Python program nor the app rejects scores outside 0–100.
- The colour change was not exactly what I asked for (the white box was kept).
