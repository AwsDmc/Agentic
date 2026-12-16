# Exercise 02 — First Card in Code

## User Prompt Template

Unlike `USER_PROMPT` in `article.py` from the previous project, which hardcoded a single fixed event directly inside the prompt string, `USER_PROMPT_TEMPLATE` uses the `{candidate_profile}` placeholder so Python's `.format()` can inject any candidate's profile at runtime. This separation lets one reusable template process an arbitrary list of candidates through the same system prompt without rewriting code or breaking output consistency.
