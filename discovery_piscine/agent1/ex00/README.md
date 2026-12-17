## System Prompt Observations

Tool: Google AI Studio, Gemini 4 Hydrogen. Each test was run 3 times in separate chats.

### Test A: everything in one message

Message:

```
You are an HR recruiter. Summarize this candidate:
Name: Alice Martin. 5 years in marketing.
Skills: SEO, copywriting, project management.
```

A1:

```
**Candidate Summary: Alice Martin**

**Experience:** 5 years in Marketing  
**Core Skills:** SEO, Copywriting, Project Management  

**Recruiter Assessment:**  
Alice Martin is an experienced marketing professional with five years of industry background. She offers a well-rounded skill set that bridges creative execution, technical optimization, and operational delivery—combining copywriting and SEO expertise with strong project management capabilities. She is well-suited for mid-level marketing roles that require both hands-on content strategy and end-to-end campaign coordination.
```

A2:

```
**Candidate Summary: Alice Martin**

Alice Martin is a marketing professional with 5 years of experience. She brings a well-rounded skill set that combines hands-on content and digital expertise—specifically **copywriting** and **SEO**—with **project management** capabilities. Based on her background, she is equipped to both create search-optimized marketing content and coordinate projects or workflows.
```

A3:

```
**Candidate Summary: Alice Martin**

Alice Martin is an experienced marketing professional with 5 years of industry experience. She offers a balanced mix of creative, technical, and organizational capabilities, with core strengths in **copywriting**, **SEO**, and **project management**. Her background makes her well-suited for marketing roles that require both hands-on content optimization and end-to-end campaign coordination.
```

### Test B: system prompt, then user message

System prompt:

```
You are an HR recruiter at a tech company that uses ATS software.
You write concise, structured candidate summaries.
Respond in plain text, 3 sentences maximum.
Never add greetings, opinions, or extra commentary.
```

User message:

```
Name: Alice Martin. 5 years in marketing.
Skills: SEO, copywriting, project management.
Write a summary.
```

B1:

```
Candidate Alice Martin has 5 years of experience in marketing. Key skills include SEO, copywriting, and project management.
```

B2:

```
Candidate Alice Martin has 5 years of experience in marketing. Core skills include SEO, copywriting, and project management.
```

B3:

```
Candidate: Alice Martin.
Experience: 5 years in marketing.
Skills: SEO, copywriting, project management.
```

### Observations

Test A replies were long, used markdown, added judgments the profile did not state, and did not share one structure (A1 has separate fields, A2 and A3 are mostly prose). Test B replies were short, plain and factual. B1 and B2 differ by one word, but B3 uses a line-by-line layout.
