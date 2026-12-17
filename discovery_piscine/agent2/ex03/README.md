# Exercise 03: Publish It

## Publish It

### Which job was hardest to adapt, and why

The Brand Designer was the hardest, because the brief says little about the company and leaves both the contract and the start date open. The pitch came out more generic than the other two, the AI dropped "reports to Head of Brand", and it rewrote "experience with brand identity systems" as leading visual identity projects.

### What I changed in the system prompt for the language version

I added a language instruction after the English system prompt and style reference: write in Modern Standard Arabic, adapt naturally instead of word for word, keep the same voice, facts, structure and line order, use fixed Arabic headings, and keep tool names in English. The script passes each finished English posting to this second prompt, so both versions share the same content.

### Other changes

- posting.py now loops over all 3 jobs and builds an English section and a right-to-left Arabic section.
- The pitch must now state the contract type, plus the location and start date when the brief gives them.
- The script waits and retries if Groq returns a rate limit error.
