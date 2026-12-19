# Study & Lecture Note Summarizer

## Task Name
Study & Lecture Note Summarizer

## Context
Every week during coursework and self-study, I take messy notes from lectures, documentation pages, and technical articles that are hard to review before exams or evaluations. I use this tool to condense raw notes into a clean, structured study sheet so I can quickly grasp the core concepts and check my understanding.

## Input
A block of raw text (pasted directly into the terminal as multi-line input) or a path to a local `.txt` or `.md` file containing lecture notes, article text, or documentation excerpts. Minimum recommended length is 2 sentences; typical input is 100 to 1,500 words.

## Expected Output
A structured plain-text study sheet in English with four labeled sections:
- **Core Idea:** 1 to 2 sentences summarizing the main concept.
- **Key Takeaways:** 3 to 5 concise bullet points covering the most important facts.
- **Action Items:** 1 to 3 concrete things to practice, build, or review next.
- **Self-Test Questions:** 3 short questions based strictly on the input text to verify recall.

Tone: clear, direct, and student-friendly (no filler or academic fluff). Maximum length: 220 words.

## Constraints
- Never invent facts, definitions, or examples that are not present in the input text.
- If the input is too short or lacks detail for a section, write `"Not specified in the provided notes."` instead of guessing.
- Always respond in the same language as the input.
- Do not include greetings, sign-offs, or introductory chatter (start directly with `Core Idea:`).
- Keep bullet points under 25 words each.
- Use plain text labels without Markdown code fences.

## Example
**Input:**
`Today we covered HTTP status codes. 200 OK means the request succeeded. 404 Not Found means the server could not find the requested resource. 401 Unauthorized means authentication is missing or invalid, while 403 Forbidden means the client is authenticated but lacks permission. 500 Internal Server Error indicates a problem on the server side. Remember to handle 429 Too Many Requests by waiting before retrying.`

**Ideal output:**
Core Idea:
HTTP status codes indicate whether a web request succeeded, failed due to a client issue, or failed on the server side.

Key Takeaways:
- 200 OK confirms the request succeeded.
- 401 Unauthorized means authentication is missing or invalid.
- 403 Forbidden means the client is authenticated but lacks permission.
- 404 Not Found means the requested resource does not exist on the server.
- 500 signals a server-side error, while 429 indicates rate limiting.

Action Items:
- Practice distinguishing 401 vs. 403 responses in error handling.
- Add retry-after-waiting logic when encountering HTTP 429.

Self-Test Questions:
1. What is the difference between a 401 and a 403 status code?
2. Which status code means the server could not locate the requested resource?
3. How should a client respond to a 429 Too Many Requests error?

---
## Tool 01

**Prompt used to generate `tool_01.py`:**
> Based on the provided `tool_template.py` (standard library only: `os`, `re`, `sys`, `json`, `urllib.request`, `urllib.error`), write a Python 3 script named `tool_01.py` for my "Study & Lecture Note Summarizer" specification (`task_01.md`).
>
> Requirements:
> - Load `GROQ_API_KEY` from `.env` in the same folder or its parent folder, calling `https://api.groq.com/openai/v1/chat/completions` with model `openai/gpt-oss-120b`.
> - Let the user choose between pasting multi-line notes in the terminal (end with two Enter presses) or providing a path to a `.txt`/`.md` file.
> - Use a `SYSTEM_PROMPT` enforcing the four sections (`Core Idea:`, `Key Takeaways:`, `Action Items:`, `Self-Test Questions:`), no invented facts, same language as input, no greetings, and a 220-word cap.
> - Print the result to the terminal and inject formatted, HTML-escaped output (`<h4 class="out-heading">`, `<ul class="out-list">`, `<ol class="out-list">`, `<p>`) between `<!-- TOOL_01_OUTPUT_START -->` and `<!-- TOOL_01_OUTPUT_END -->` in `dashboard/index.html`, keeping the markers intact so the script can be re-run.
> - Skip injection with an `[INFO]` message if `dashboard/index.html` does not exist yet (for standalone testing in `ex01/`).

**What you had to fix and how many iterations it took:**
It took **2 iterations** to get right:
1. In the first version, `re.sub` used the replacement string directly, which breaks if the AI output contains backslashes (e.g., regex or LaTeX notes). Switching to `lambda _: replacement` fixed that safely.
2. HTML special characters (`<`, `>`, `&`) inside technical notes could break the dashboard layout, so adding `html.escape()` and resolving `dashboard/index.html` relative to the script directory (`SCRIPT_DIR`) made re-running reliable from any terminal path.

**Why this tool is useful for you specifically (2 sentences):**
It saves me from re-reading walls of unstructured lecture notes and documentation before peer evaluations by turning them into a scannable study sheet with concrete action items in seconds. Having self-test questions tied strictly to my own notes keeps my review focused on what was actually covered without fluff or hallucinated trivia.

---
## Dashboard

**Prompt used to generate the dashboard design:**
> Redesign `dashboard/index.html` and `dashboard/style.css` for my Agentic 4x0 personal AI toolkit ("My AI Toolkit").
>
> Include:
> - A clean dark-slate header with `Awos Ba'oni`, title "My AI Toolkit", and a one-sentence tagline: "Turning messy study notes into structured summaries and active-recall flashcards."
> - A `SKILLS.md Collection` section displaying all 6 files from this week in a responsive card grid (Journalist 0x0, HR Recruiter 1x0, Communications 2x0, Sales 3x0, Task 01: Study & Lecture Note Summarizer, Task 02: Flashcard & Quiz Generator), each with a badge and one-line description.
> - A `Live Tool Outputs` two-column card grid for Tool 01 and Tool 02, each with a tool number badge, title, short description, and empty placeholder wrapped strictly inside `<!-- TOOL_01_OUTPUT_START -->` ... `<!-- TOOL_01_OUTPUT_END -->` and `<!-- TOOL_02_OUTPUT_START -->` ... `<!-- TOOL_02_OUTPUT_END -->`.
> - Dedicated CSS classes matching the Python injectors (`.output-meta`, `.out-heading`, `.out-list`, `.flashcard-item`, `.flashcard-q`, `.flashcard-a`, `.review-tip`).
> - A crisp light-surface body (`#f4f7f9`) paired with slate navy (`#0f172a`) and 42-inspired teal (`#0d9488`) accents, clean system typography, subtle shadows, and full mobile responsiveness with zero external dependencies.

**Final Reflection:**
This week I built a set of `SKILLS.md` specifications across four roles—journalist, HR recruiter, communications, and sales—and finished by creating two Python tools connected to a single local dashboard. The two tools work as a simple study pair: `tool_01.py` turns raw notes into a short structured sheet, and `tool_02.py` converts that summary into active-recall flashcards. What stood out to me was how much difference clear constraints and edge-case details in a prompt make; tightening the prompt after Exercise 01 prevented issues like broken HTML and regex escapes in Exercise 02. Putting everything together into a working dashboard made the idea of an AI agent clearer—it is just a specification, a real input, an API call, and an automated output update. Going forward, I can see myself using these two scripts whenever I need to skim long documentation or review notes quickly before evaluations instead of reading everything manually. Having a clean template also makes it straightforward to automate other repetitive tasks whenever they actually get in my way.
