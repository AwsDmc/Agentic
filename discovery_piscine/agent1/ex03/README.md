# Exercise 03 — Three Profiles, One Format

## Format Robustness

### Which candidate broke the format and what happened

**Candidate 3** broke the baseline Exercise 02 format because every profile field (`Name`, `Current role`, `Experience`, `Skills`) is `unknown` and the note states `Profile received incomplete. No further information available.` Without explicit fallback instructions for missing data, an AI either refuses the summary template with an apologetic explanation, drops the `SKILLS:` bullets, or invents placeholder experience to satisfy the prompt.

### How I handled the incomplete profile

In `SYSTEM_PROMPT_LABELED`, I added an explicit missing-data rule forbidding the model from refusing the format, apologizing, or inventing facts. When information is missing or `unknown`, it outputs `Not provided` for the candidate name and role, keeps the bullet structure intact with a single item (`- Not provided (incomplete profile)`), and writes a single `HOLD` sentence in `VERDICT:` stating that screening cannot proceed until a complete profile is received.

### How I adapted the system prompt for the prose version

To meet Legal's requirement of removing labeled fields (`CANDIDATE:`, `SKILLS:`, `VERDICT:`) without losing consistency, `SYSTEM_PROMPT_PROSE` could not just delete the labels—doing only that would leave sentence fragments and bullet lists. Instead, I replaced both labels and bullet points with a strict single-paragraph, 3-sentence narrative structure (Sentence 1: name and current/last role; Sentence 2: up to 3 key skills; Sentence 3: one-sentence shortlist, pass, or hold verdict) along with a prose missing-data fallback so Candidate 3 still renders in 3 grammatical, factual sentences.
