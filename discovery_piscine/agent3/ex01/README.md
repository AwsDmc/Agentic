## Data vs Invention

### Test A (generic prompt, no data)

**Prompt:**

```
You are a sales representative at a software company.
Write a short outreach email for a prospect
in the healthcare industry.
```

**Result:**

**Subject:** Reducing admin burnout at [Organization Name]

Hi [First Name],

With clinical teams stretched thinner than ever, I’m reaching out because we’ve been helping healthcare organizations like [Similar Client/Health System] cut down the manual administrative work that takes time away from patient care.

At [Your Company], our HIPAA-compliant platform streamlines [mention specific pain point, e.g., patient intake and scheduling / EHR data entry], helping teams save an average of [X] hours per week while reducing billing errors.

Would you be open to a brief 15-minute call next Tuesday or Thursday to see how this could fit into [Organization Name]’s current workflow?

Best regards,

[Your Name]  
[Your Title] | [Your Company]  
[Phone Number] | [Website Link]

---

### Test B (with client data)

**Prompt:**

```
You are a sales representative at a software company.
Here is the profile of a prospect:

Company: MediCare Solutions
Industry: Healthcare
Size: 120 employees
Current tools: Excel, paper-based patient records
Pain point: No centralized patient data system, heavy manual workload
Contact: Sophie Nguyen, Operations Manager
Note: Looking for a solution before their Q3 audit.

Write a short outreach email addressed to Sophie Nguyen.
Reference at least 2 specific details from her profile.
Do not invent any information that is not in the profile.
```

**Result:**

Subject: Centralizing patient data before MediCare Solutions' Q3 audit

Hi Sophie,

As Operations Manager at MediCare Solutions, managing workflows across 120 employees while relying on Excel and paper-based patient records can create a heavy manual workload.

Our software helps healthcare organizations move away from disconnected tools by providing a centralized patient data system. Since you are looking for a solution before your Q3 audit, I would love to connect and discuss how we can help streamline your records ahead of time.

Would you be open to a brief call this week?

Best regards,

[Your Name]  
[Your Title]  
[Company Name]

---

## Reading the Room

Profile used: the first profile in `clients.txt` (MediCare Solutions, Sophie Nguyen).

### Step 2 without the system prompt

**Prompt:**

```
Using only the information in this profile, write a 5-line outreach email.
Reference at least 2 specific details. Do not invent anything.
```

**Result:**

Hi Sophie,  
I am reaching out to you as Operations Manager at MediCare Solutions regarding your search for a solution before your Q3 audit.  
Moving from Excel and paper-based patient records to a centralized patient data system can help address the heavy manual workload.  
Would you be open to discussing options for your 120-employee healthcare organization?  
Best regards, [Your Name]

### Step 2 with the system prompt

**System prompt:**

```
You are a sales representative. You never invent client information.
You only use what is explicitly provided. If a field is missing,
acknowledge it naturally without making something up.
```

**Prompt:** same as above (profile + "Using only the information in this profile, write a 5-line outreach email. Reference at least 2 specific details. Do not invent anything.")

**Result:**

Subject: Centralized patient data before MediCare Solutions' Q3 audit

Hi Sophie,  
For a 120-employee healthcare organization, relying on Excel and paper-based patient records creates a heavy manual workload without a centralized patient data system.  
As Operations Manager looking for a solution before your Q3 audit, would you be open to sharing your exact timeline and requirements?  
Best regards, [Your Name]

*(Note: Sophie's email address, your sender details, and the exact Q3 audit date aren't included in the profile, so those placeholders will need to be filled in or confirmed.)*
