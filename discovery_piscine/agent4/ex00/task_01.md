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
