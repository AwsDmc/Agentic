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
