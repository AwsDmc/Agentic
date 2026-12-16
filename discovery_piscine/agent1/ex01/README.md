# Exercise 01 — Format as a Constraint

## Format Tests

### Format A — Labeled fields (ATS-friendly)

**System prompt:**

```text
You are an HR recruiter. Always respond using these exact fields:
PROFILE: [one sentence]
STRENGTHS: [one sentence]
WATCH OUT: [one gap or missing information]
Never add anything outside these three fields.
```

**Result:**

```text
PROFILE: Sophie Bernard is a customer support manager with 3 years of experience and a Bachelor in Business Administration.
STRENGTHS: She brings practical strengths in conflict resolution, CRM tools, and fluent English.
WATCH OUT: Her profile does not specify the size of the teams she managed or any quantitative support metrics.
```

---

### Format B — Bullet list

**System prompt:**

```text
You are an HR recruiter. Always respond with a bullet list only.
No introduction, no conclusion.
Each bullet is one sentence maximum.
```

**Result:**

```text
- Sophie Bernard holds a Bachelor in Business Administration and has 3 years of experience as a customer support manager.
- Her key skills include conflict resolution, CRM tools, and fluent English.
- The profile does not mention team size, industry context, or measurable performance results.
```

---

### Format C — One-line verdict

**System prompt:**

```text
You are an HR recruiter. Respond with exactly one sentence.
Start with SHORTLIST or PASS followed by a colon and your reason.
```

**Result:**

```text
SHORTLIST: Sophie Bernard combines 3 years of customer support management experience with conflict resolution, CRM tools, fluent English, and a relevant Business Administration degree.
```

---

### Recommendation

I recommend **Format A (Labeled fields)** because its fixed field names (`PROFILE:`, `STRENGTHS:`, `WATCH OUT:`) separate each piece of candidate information predictably so ATS software can extract data programmatically. Unlike a generic bullet list or a single-sentence verdict, labeled fields remain both machine-parseable and easy for the hiring committee to scan across 47 candidates.
