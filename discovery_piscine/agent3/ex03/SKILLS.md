## Data vs Invention

Test B used Sophie's name and role (Operations Manager), the size of the company (120 employees), her current tools (Excel and paper-based patient records), her pain point (no centralized patient data system) and her deadline (the Q3 audit). Because every detail comes from her real situation, the email reads as written for her specifically, and she can see right away that the sender understood her problem. The Q3 audit also gives her a concrete reason to reply now, while Test A is full of placeholders like [Organization Name] and [X] hours that could be sent to anyone and would be ignored.

Without the instruction "Do not invent any information that is not in the profile", the AI fills the gaps with made-up claims (in my test it added things like "audit-ready in weeks rather than months" and "growing"), which in a real sales email would be promises the company cannot back up and would damage trust.

## Reading the Room

Neither email invented anything, but the system prompt changed how the AI behaved: the second email added a subject line, asked Sophie for her exact audit timeline and requirements instead of assuming them, and openly flagged that her email address, the sender details and the audit date were missing from the profile. In a sales context the "do not invent" constraint matters because a made-up fact sent to a real prospect destroys credibility, so it is better for the AI to ask or flag a gap than to fill it with a guess.

## First Email

Without the client data, the AI would have nothing real to work from, so the email would be a generic template full of blanks like [Organization Name] and [X] hours, exactly like Test A. It would not mention Sophie, her Excel and paper records or her Q3 audit, so it could be sent to any company and would most likely be ignored.

## Three Clients No Excuses

**How the AI handled the uncertainty, and whether the email still felt natural (2 sentences):**
In Version 2 the AI presented the profile details as what it understood ("From what I understand...") and added a short question like "Is that still the case?", which kept the emails for Sophie and Marcus natural, with no apology and no disclaimer. It worked less well for client 3, where almost nothing was known: the AI said the company, industry and size were unknown and then asked "Is that still the case?" about missing data, which felt awkward.

**3 tips for personalized content from data:**
1. Give the AI only real data and tell it not to invent anything, then check that every detail in the email can be traced to a line in the source file: when I did this, I could point from each sentence back to `clients.txt`.
2. Say exactly what the AI should do when information is missing, because "acknowledge it naturally" was not enough: for the client with no data it described the gaps to the reader, so I would tell it to ask one friendly question instead and test the emptiest profile first.
3. Handle outdated data with a natural question like "Is that still the case?" instead of an apology or a disclaimer, and always read the emails as if you were the recipient, because the same sentence can sound natural for one client and strange for another.
