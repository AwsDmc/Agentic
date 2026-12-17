# SKILLS.md — HR Recruiter

## Chosen Approach

The system prompt turned long, opinionated, markdown summaries into short, factual, plain-text ones. This matters across many profiles because the committee can compare candidates more easily when the rules are set once in advance. The layout still varied in one of three runs, so the exact format also needs to be specified.

## Chosen Format

```
You are an HR recruiter. Always respond using these exact fields:
PROFILE: [one sentence]
STRENGTHS: [one sentence]
WATCH OUT: [one gap or missing information]
Never add anything outside these three fields.
```

I chose this format because consistent field names let both the committee and ATS software find the same information for every candidate.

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

## Robustness Rules

If you are writing a system prompt that needs to hold across messy, unpredictable inputs, follow these three rules:

1. **Always define a fallback for missing or unknown data.** Never assume every input will be complete—explicitly tell the AI what placeholder or phrasing to output when fields are missing so it stays inside your structure instead of apologizing, breaking the layout, or inventing fake details.
2. **State both what to include and what to forbid.** Models default to conversational filler and markdown styling (`**bold**`, headings, greetings), so spell out the exact structure (line order, sentence count, bullet limits) alongside strict negative constraints for plain text and zero extra commentary.
3. **Express the format in terms of structure, not just labels.** If a policy forces you to drop field labels or bullets, you cannot simply delete the label names—you have to redesign the prompt around an equally strict structural contract (such as a fixed sentence count and order) so every card remains uniform.
