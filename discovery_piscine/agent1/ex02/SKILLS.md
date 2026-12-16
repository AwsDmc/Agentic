# SKILLS.md — HR Recruiter

## Chosen Approach

Moving the role, formatting rules, and negative constraints into the system prompt separates permanent instructions from the candidate data sent in each user message. Without a system prompt, the AI improvises its structure, tone, and length on every run, making outputs inconsistent across multiple profiles. Fixing those rules in the system prompt ensures every candidate summary follows the exact same structure across all 47 applications.

---

## Chosen Format

```text
You are an HR recruiter. Always respond using these exact fields:
PROFILE: [one sentence]
STRENGTHS: [one sentence]
WATCH OUT: [one gap or missing information]
Never add anything outside these three fields.
```

I chose Format A (labeled fields) because consistent, named field prefixes allow ATS software and automated scripts to parse and extract every section reliably without guessing.

---

## First Card Prompts

**System prompt used in `profile.py`:**

```text
You are an HR recruiter screening candidates for an Applicant Tracking System (ATS).
Always respond in plain text using these exact labeled fields and structure, with nothing before or after:

CANDIDATE: [Full Name] — [Current or last role]
SKILLS:
- [Skill item 1]
- [Skill item 2]
- [Skill item 3]
VERDICT: [Exactly one sentence stating SHORTLIST or PASS and the reason.]

Rules:
- Keep the skill summary to 3 bullet points maximum, each starting with "- ".
- Write the VERDICT as a single sentence.
- Use plain text only: never use markdown formatting (no **, *, #, or code blocks) and never add greetings, commentary, or extra fields.
- Only use facts present in the candidate profile.
```

**User prompt template used in `profile.py`:**

```text
Here is the candidate profile to summarize:

{candidate_profile}

Write a structured summary following the format defined in your instructions.
```

**What the output would look like without the system prompt:**

Without the system prompt, the AI would treat the request as an open-ended writing task, adding conversational greetings, markdown headings, varying bullet counts, or multi-paragraph commentary that differs on every run. As a result, the injected HTML card in `index.html` would display inconsistent sections and raw markdown symbols instead of a uniform, structured recruiter card.
