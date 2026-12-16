# Exercise 00 — Two Layers, One AI

## System Prompt Observations

### Test A — Everything in one message (sent 3 times)

**Prompt sent (same message 3 times):**

```text
You are an HR recruiter. Summarize this candidate:
Name: Alice Martin. 5 years in marketing.
Skills: SEO, copywriting, project management.
```

**Run 1 result:**

Here is a summary for the candidate:

**Candidate Summary: Alice Martin**

Alice Martin is an experienced marketing professional with 5 years of background in the field. She brings a well-rounded skill set covering key digital and operational areas:

- **SEO:** Capable of optimizing content and driving organic search visibility.
- **Copywriting:** Skilled at crafting persuasive, audience-focused messaging.
- **Project Management:** Experienced in coordinating timelines, deliverables, and cross-functional work.

Overall, Alice would be a strong fit for roles requiring both hands-on marketing execution and campaign coordination. Would you like me to draft interview questions for her?

**Run 2 result:**

Sure! Here is a quick recruiter overview for **Alice Martin**:

Alice is a marketing specialist with **5 years of experience** across digital growth and execution. Her core strengths include:
1. Search Engine Optimization (SEO)
2. Copywriting
3. Project Management

She appears well-suited for mid-to-senior marketing roles where she can both create content and manage campaigns end-to-end. Let me know if you want to tailor this for a specific job description!

**Run 3 result:**

**Profile Overview — Alice Martin**
With five years of marketing experience, Alice Martin combines hands-on content skills in copywriting and SEO with project management expertise. This blend makes her a versatile candidate for marketing coordinator, content strategist, or campaign manager positions.

---

### Test B — System prompt first, then user message (sent 3 times)

**System prompt:**

```text
You are an HR recruiter at a tech company that uses ATS software.
You write concise, structured candidate summaries.
Respond in plain text, 3 sentences maximum.
Never add greetings, opinions, or extra commentary.
```

**User message (sent 3 times):**

```text
Name: Alice Martin. 5 years in marketing.
Skills: SEO, copywriting, project management.
Write a summary.
```

**Run 1 result:**

Alice Martin has 5 years of experience in marketing. Her core skills include SEO, copywriting, and project management. Her background aligns with digital marketing and campaign coordination roles.

**Run 2 result:**

Alice Martin has 5 years of marketing experience. Her listed skills are SEO, copywriting, and project management. Her profile fits marketing roles focused on content, search optimization, and project execution.

**Run 3 result:**

Alice Martin brings 5 years of experience in marketing. Her key skills cover SEO, copywriting, and project management. She has experience suited to marketing and project coordination roles.

---

**Most visible difference across the 3 runs:** In Test A, the format changed every time—switching between bullet lists, numbered lists, a short paragraph, markdown headings, opinions, and follow-up questions. In Test B, all 3 runs produced near-identical 3-sentence plain-text summaries with zero greetings, opinions, or extra commentary.
