# Flashcard & Quiz Generator

## Task Name
Flashcard & Quiz Generator

## Context
After condensing lecture notes or reading technical documentation, I need an active-recall way to test myself instead of passively re-reading summaries. I use this tool to convert study notes or a summary into short question-and-answer flashcards that I can run through quickly before peer evaluations or exams.

## Input
Either a pasted study summary (such as the output from `tool_01.py`), raw topic notes entered as multi-line terminal input, or a path to a `.txt`/`.md` file. Optional: the user can specify how many flashcards to generate (default: 5, range: 3 to 10).

## Expected Output
A numbered set of flashcards (5 by default) in plain text. Each flashcard uses a consistent two-line format:
- `Q1: <concise question>`
- `A1: <clear, direct answer in 1 to 2 sentences>`

Followed by a final 1-line `Review Tip:` suggesting which single concept from the set is easiest to confuse and worth checking twice.
Tone: crisp, neutral, and focused on active recall. Maximum length: 280 words.

## Constraints
- Base every question and answer strictly on facts present in the input text; never invent extra trivia.
- Do not write yes/no questions; every question must require recalling a specific concept, difference, or process.
- Keep each answer under 35 words.
- Avoid repeating the exact same fact across multiple flashcards.
- Always respond in the same language as the input.
- Do not add greetings, sign-offs, or preamble text (start directly with `Q1:`).

## Example
**Input:**
`HTTP status codes: 200 OK means success. 401 Unauthorized means authentication is missing or invalid. 403 Forbidden means authenticated but no permission. 404 Not Found means the resource does not exist. 429 Too Many Requests means you hit a rate limit and should wait before retrying. (Count: 3)`

**Ideal output:**
Q1: What distinguishes HTTP 401 Unauthorized from HTTP 403 Forbidden?
A1: 401 means authentication is missing or invalid, whereas 403 means the client is authenticated but lacks permission to access the resource.

Q2: What should a client do when it receives HTTP 429 Too Many Requests?
A2: It has hit a rate limit and should wait before retrying the request.

Q3: Which status code indicates that a requested resource does not exist on the server?
A3: HTTP 404 Not Found.

Review Tip: Double-check the distinction between 401 (who you are) and 403 (what you are allowed to do), as they are often mixed up.

---
## Tool 02

**Prompt used to generate `tool_02.py`:**
> Based on `tool_template.py` and the lessons from `tool_01.py` (Python 3 standard library only, `.env` lookup in script/parent folder, Groq `openai/gpt-oss-120b`, `SCRIPT_DIR`-relative path to `dashboard/index.html`, `html.escape()` on all dynamic text, and `lambda _: replacement` inside `re.sub`), write `tool_02.py` for my "Flashcard & Quiz Generator" (`task_02.md`).
>
> Requirements:
> - Input: let the user choose between pasting a study summary/notes (multi-line, ended by two Enter presses) or reading from a `.txt`/`.md` file, then ask for the number of flashcards from 3 to 10 (default 5, gracefully falling back to 5 on invalid input).
> - `SYSTEM_PROMPT`: enforce numbered `Q1:` / `A1:` pairs followed by one `Review Tip:` line; no yes/no questions; no invented facts; answers under 35 words; same language as input; no preamble; under 280 words.
> - Formatting & injection: parse each `Q`/`A` pair into `<div class="flashcard-item">` cards (`<p class="flashcard-q">`, `<p class="flashcard-a">`) and wrap `Review Tip:` in `<p class="review-tip">`. Include a `Last updated` timestamp and inject between `<!-- TOOL_02_OUTPUT_START -->` and `<!-- TOOL_02_OUTPUT_END -->` while keeping markers intact.
> - If `dashboard/index.html` is absent (e.g., running standalone in `ex02/`), print an `[INFO]` message instead of exiting with an error.

**How this prompt differed from the one you wrote in Exercise 01 and why:**
Compared to Exercise 01, I baked the defensive fixes directly into the first prompt—explicitly specifying `html.escape()`, `lambda _: replacement` for `re.sub`, `SCRIPT_DIR`-relative paths, and fallback handling for invalid numeric input. I also defined the exact HTML wrapper classes (`flashcard-item`, `flashcard-q`, `flashcard-a`, `review-tip`) up front so the dashboard card styling matched the output on the very first run with no rework needed.

**How this tool complements the first one in your daily life (2 sentences):**
While `tool_01.py` turns messy raw notes into a concise summary I can read in a minute, `tool_02.py` takes that exact summary and converts it into active-recall flashcards I can test myself with. Together they form a complete two-step study loop—condense first, then quiz—that replaces passive re-reading before exams and evaluations.
