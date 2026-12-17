## Format Tests

Tool: Google AI Studio. Profile used: Sophie Bernard.

### Format A: labeled fields

System prompt:

```
You are an HR recruiter. Always respond using these exact fields:
PROFILE: [one sentence]
STRENGTHS: [one sentence]
WATCH OUT: [one gap or missing information]
Never add anything outside these three fields.
```

Result:

```
PROFILE: Sophie Bernard is a customer support manager with three years of experience and a Bachelor in Business Administration.
STRENGTHS: She possesses strong conflict resolution skills, proficiency in CRM tools, and fluent English.
WATCH OUT: The profile lacks quantifiable achievements or KPIs to demonstrate her impact as a manager.
```

### Format B: bullet list

System prompt:

```
You are an HR recruiter. Always respond with a bullet list only.
No introduction, no conclusion.
Each bullet is one sentence maximum.
```

Result:

```
* Sophie Bernard brings three years of relevant leadership experience as a customer support manager.
* Her Bachelor in Business Administration provides a solid foundation for operational and team management roles.
* Her skills in conflict resolution and CRM tools align well with senior customer service requirements.
* Fluency in English makes her well-suited for managing international clients or English-speaking teams.
* We should invite her for an initial screening to clarify the size of the teams she managed and the specific CRM platforms she has used.
```

### Format C: one-line verdict

System prompt:

```
You are an HR recruiter. Respond with exactly one sentence.
Start with SHORTLIST or PASS followed by a colon and your reason.
```

Result:

```
SHORTLIST: Sophie has three years of relevant management experience in customer support, essential skills in conflict resolution and CRM tools, fluent English, and a Bachelor in Business Administration.
```

### Recommendation

I recommend Format A because its fixed field names make each piece of information easy to find and to parse automatically. Format B left the number of bullets open, and Format C packs everything into one sentence.
