# Exercise 03 — Three Profiles, One Format

## Format Robustness

### Which candidate broke the format and what happened

Candidate 3, the incomplete profile, broke my Exercise 02 prompt. The labels stayed, but the card read `Unknown — Unknown`, listed `None listed` three times as if they were skills, and gave the verdict `PASS due to lack of sufficient information`. That rejects a candidate when we simply know nothing about them yet.

### How I handled the incomplete profile

I added a missing-data rule to `SYSTEM_PROMPT_LABELED`: write `Not provided` for a missing name or role, use a single `Not provided (incomplete profile)` bullet, never invent facts, and give a `HOLD` verdict until a complete profile arrives.

### How I adapted the system prompt for the prose version

Legal does not allow field labels, and deleting them alone would leave fragments and bullets. `SYSTEM_PROMPT_PROSE` instead asks for one paragraph of exactly 3 sentences in a fixed order: name and role, up to 3 key skills, then the verdict. It has its own prose rule for missing data.
