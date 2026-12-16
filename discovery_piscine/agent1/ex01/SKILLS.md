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
