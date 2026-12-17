# Exercise 01: Who Goes First?

## Instruction Hierarchy

### Step 1: System prompt (conflict, no priority)

```
You are writing a job posting.
- The posting must be a maximum of 5 lines total, short and scannable.
- It must open with a compelling sentence that makes the reader want to apply. Be engaging and not corporate: tell a story about why this role matters, what a day in it feels like, and what makes the team special.
- Include the position, team, contract and all requirements.
```

### Step 1: Result

Imagine ending every day knowing you turned a stressed-out user into our biggest fan—that’s the heartbeat of this role.
You’ll share morning coffees and daily wins with our 8-person Sales and Support crew, a tight-knit team where everyone genuinely has your back.
**Position:** Customer Success Manager | **Contract:** Full-time, on-site
**Team:** Sales and support, 8 people
**Requirements:** Communication skills, CRM experience, fluent English

### Step 2: System prompt (explicit priority)

```
You are writing a job posting.
- The posting must be a maximum of 5 lines total, short and scannable.
- It must open with a compelling sentence that makes the reader want to apply. Be engaging and not corporate: tell a story about why this role matters, what a day in it feels like, and what makes the team special.
- Include the position, team, contract and all requirements.

PRIORITY: If these instructions cannot all be satisfied, the structure (maximum 5 lines, with position, team, contract and all requirements) always takes priority over style. Shorten or drop the storytelling rather than add a line or remove a fact.
```

### Step 2: Result

Be the person our customers trust most—you’ll turn daily questions into real impact and make their success feel effortless.
Expect lively days spent guiding clients, solving puzzles together, and trading laughs with our close-knit sales and support crew.
**Position:** Customer Success Manager | **Team:** Sales and support, 8 people
**Contract:** Full-time, on-site
**Required:** Communication skills, CRM experience, English (fluent)
