"""
posting.py
----------
Base script for Agentic 2x0 - Two Minds, One Voice

This script:
  1. Loads your API key from the .env file
  2. Reads job briefs from jobs.txt
  3. Sends each brief to the AI with your combined prompts
  4. Injects the results into index.html as job postings

Unlike profile.py from the previous project, this script has THREE sections
to fill in: a system prompt, a style reference, and a user prompt.

Your only task: fill in those three sections below.
Do not modify anything else unless you know what you are doing.

Usage:
    python3 posting.py
"""

import os
import re
import sys

import json
import time
from html import escape
import urllib.request
import urllib.error


# ============================================================
# Configuration
# ============================================================

GROQ_URL   = "https://api.groq.com/openai/v1/chat/completions"
GROQ_MODEL = "openai/gpt-oss-120b"
TEMPERATURE    = 0.5   # Balanced: consistent structure, some creative flexibility
MAX_TOKENS     = 2000

SCRIPT_DIR            = os.path.dirname(os.path.abspath(__file__))
HTML_OUTPUT_FILE      = os.path.join(SCRIPT_DIR, "index.html")
HTML_JOBS_PLACEHOLDER = "<!-- JOB_POSTINGS -->"
JOBS_FILE             = os.path.join(SCRIPT_DIR, "jobs.txt")
JOB_SEPARATOR         = "---"

HTML_TEMPLATE = """\
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Job Postings</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>

    <header class="site-header">
        <div class="header-inner">
            <p class="publication-label">Communications</p>
            <h1 class="publication-name">We're Hiring</h1>
            <p class="publication-tagline">Come build something worth building.</p>
        </div>
    </header>

    <main class="container">
        <!-- JOB_POSTINGS -->
    </main>

    <footer class="site-footer">
        <p>Agentic 2x0 &mdash; Two Minds, One Voice &mdash; Discovery Piscine AI</p>
    </footer>

</body>
</html>
"""


# ============================================================
# Load .env
# ============================================================

def load_env() -> None:
    """Load key=value pairs from .env into os.environ."""
    script_dir = os.path.dirname(os.path.abspath(__file__))
    parent_dir = os.path.dirname(script_dir)
    candidates = [
        os.path.join(script_dir, ".env"),
        os.path.join(parent_dir, ".env"),
    ]

    filepath = None
    for candidate in candidates:
        if os.path.exists(candidate):
            filepath = candidate
            break

    if filepath is None:
        print()
        print("  [ERROR] .env file not found.")
        print()
        print("  Create a file named '.env' in one of these folders:")
        print(f"    - {script_dir}/")
        print(f"    - {parent_dir}/")
        print()
        print("  Add this line inside it:")
        print()
        print("         GROQ_API_KEY=your_key_here")
        print()
        print("  If you need help, ask a member of the organisation.")
        print()
        sys.exit(1)

    with open(filepath, "r", encoding="utf-8") as f:
        for line_number, line in enumerate(f, start=1):
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if "=" not in line:
                print(f"  [WARNING] .env line {line_number} is not valid. Skipping.")
                continue
            key, value = line.split("=", 1)
            os.environ[key.strip()] = value.strip()


# ============================================================
# Validate API key
# ============================================================

def get_api_key() -> str:
    """Read and validate the Groq API key."""
    key = os.environ.get("GROQ_API_KEY", "").strip()

    if not key or key == "your_key_here":
        print()
        print("  [ERROR] GROQ_API_KEY is missing or still set to the placeholder.")
        print("  Open .env and set your real key.")
        print("  Get a free key at: https://console.groq.com")
        print("  Need help? Ask a member of the organisation.")
        print()
        sys.exit(1)

    return key


# ============================================================
# Groq API call
# ============================================================

def call_ai(system_prompt: str, user_prompt: str) -> str:
    """
    Send a system prompt and a user prompt to the AI via Groq.

    Note: temperature is set to 0.5 here — a balance between
    the creativity needed for engaging copy (higher temp)
    and the consistency needed for structured output (lower temp).
    """
    api_key = get_api_key()

    payload = json.dumps({
        "model":    GROQ_MODEL,
        "messages": [
            {"role": "system", "content": system_prompt.strip()},
            {"role": "user",   "content": user_prompt.strip()},
        ],
        "temperature": TEMPERATURE,
        "max_tokens":  MAX_TOKENS,
        "reasoning_effort": "low",
    }).encode("utf-8")

    req = urllib.request.Request(
        GROQ_URL,
        data=payload,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type":  "application/json",
            "User-Agent":    "python-urllib/3",
        },
    )

    print()
    print("  Sending your prompt to the AI...")

    for attempt in range(4):
        try:
            with urllib.request.urlopen(req, timeout=60) as resp:
                data    = json.loads(resp.read().decode("utf-8"))
                content = data["choices"][0]["message"]["content"].strip()
            break
        except urllib.error.HTTPError as e:
            status = e.code
            body   = e.read().decode("utf-8")

            if status == 429 and attempt < 3:
                print("  Rate limit reached, waiting 30 seconds...")
                time.sleep(30)
                continue

            if status == 401:
                print()
                print("  [ERROR] Authentication failed (HTTP 401).")
                print("  Your API key is invalid or has been revoked.")
                print("  Go to https://console.groq.com and check your key.")
                print()
            elif status == 429:
                print()
                print("  [ERROR] Too many requests too quickly (HTTP 429).")
                print("  Wait 60 seconds and try again.")
                print()
            else:
                print()
                print(f"  [ERROR] Unexpected API response (HTTP {status}).")
                print(f"  Details: {body}")
                print()
                print("  If this keeps happening, ask a member of the organisation for help.")
                print()
            sys.exit(1)
        except OSError:
            print()
            print("  [ERROR] Could not connect to api.groq.com.")
            print("  Check your internet connection and try again.")
            print()
            sys.exit(1)

    print("  Response received.")
    print()

    return content


# ============================================================
# Read job briefs from file
# ============================================================

def load_jobs(filepath: str = JOBS_FILE) -> list:
    """
    Read job briefs from a text file.
    Briefs are separated by '---' on its own line.
    Returns a list of brief strings.
    """
    if not os.path.exists(filepath):
        print()
        print(f"  [ERROR] '{filepath}' not found.")
        print(f"  Make sure '{filepath}' is in the same folder as posting.py.")
        print(f"  If you need help, ask a member of the organisation.")
        print()
        sys.exit(1)

    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()

    # Split only on '---' that stands alone on its own line; ignore comment lines
    raw_chunks = re.split(r'^---$', content, flags=re.MULTILINE)
    jobs = []
    for chunk in raw_chunks:
        clean_lines = [l for l in chunk.split('\n') if not l.strip().startswith('#')]
        clean = '\n'.join(clean_lines).strip()
        if clean:
            jobs.append(clean)

    if not jobs:
        print(f"  [ERROR] No job briefs found in '{filepath}'.")
        sys.exit(1)

    return jobs


# ============================================================
# Generate index.html
# ============================================================

def build_section(heading: str, postings: list, lang: str, direction: str) -> str:
    """Build one titled block of postings in a given language."""
    cards = []
    for i, posting in enumerate(postings, start=1):
        lines = "\n".join(
            f"            <p>{escape(line.strip())}</p>" if line.strip() else "            <br>"
            for line in posting.split("\n")
        )
        cards.append(
            f'        <div class="posting">\n'
            f'            <div class="posting-number">Position {i}</div>\n'
            f'{lines}\n'
            f'        </div>'
        )
    return (
        f'        <h2>{heading}</h2>\n'
        f'        <div class="postings-list" lang="{lang}" dir="{direction}">\n'
        + "\n\n".join(cards)
        + '\n        </div>'
    )


def generate_html(english: list, arabic: list, html_file: str = HTML_OUTPUT_FILE) -> None:
    """Regenerate index.html with an English section and an Arabic section."""
    sections = "\n\n".join([
        build_section("English postings", english, "en", "ltr"),
        build_section("الإعلانات بالعربية", arabic, "ar", "rtl"),
    ])
    html = HTML_TEMPLATE.replace(HTML_JOBS_PLACEHOLDER, sections)

    with open(html_file, "w", encoding="utf-8") as f:
        f.write(html)

    print(f"  {len(english)} English and {len(arabic)} Arabic posting(s) written to '{html_file}'.")
    print()


# ============================================================
# YOUR PROMPTS -- edit only this section
# ============================================================
#
# This script has THREE sections to fill in:
#
# SYSTEM_PROMPT      The rules the AI must follow: structure constraints
#                    from your HR SKILLS.md and your hierarchy instruction
#                    (which takes priority when style and structure conflict).
#
# STYLE_REFERENCE    Paste the most relevant part of your journalist
#                    SKILLS.md here — your bio, persona description, or
#                    the system prompt you used in the first project.
#                    This excerpt is added directly to the system prompt,
#                    giving the AI a concrete example to model from.
#
# USER_PROMPT_TEMPLATE  The actual request for each job brief.
#                    Like in the previous project, {job_brief} is replaced
#                    automatically with each brief at runtime.
#
# Reminder: temperature is 0.5 — balanced between style and structure.
#           You have 50 free API calls per day.
# ============================================================

SYSTEM_PROMPT = """
You are an HR recruiter writing job postings for a company.
Every posting must follow this exact structure, in this order:
1. A title on the first line that makes the role sound worth applying for.
2. A company pitch of 2 sentences maximum. It must state the contract type, plus the location or work arrangement and the start date whenever the brief gives them.
3. The heading "Requirements:" followed by one short line per requirement, each starting with "- ". Put nice-to-haves under a "Nice to have:" heading in the same format.
4. One closing sentence that gives the reader a reason to act now.

Write plain text only: no markdown, no ** and no #.
Use only facts from the job brief. Never invent a company name, salary or benefit.
Never add anything outside this structure.

PRIORITY: When style and structure conflict, structure always wins. Apply the style only to the wording inside the structure.
Take only the voice from the style reference, not its subject, name or publication.
"""

STYLE_REFERENCE = """
Omar Haddad has covered video game culture and the indie scene for Pixel Dispatch for eight years. He specializes in the weird, brilliant, and occasionally broken games built by small teams with massive ideas. He is fascinated by the human fingerprints behind the code and by the strange communities that form around these games. He writes with humor and genuine curiosity, always hunting for the next great story hiding beneath the mainstream radar.
"""

USER_PROMPT_TEMPLATE = """
Here is the job brief to turn into a posting:

{job_brief}

Apply the structure and style from your instructions.
The posting must feel like it was written by the same person as all the others.
"""


ARABIC_INSTRUCTION = """
LANGUAGE VERSION: Write the whole posting in Modern Standard Arabic.
You will receive the finished English posting. Adapt it naturally, not word for word, so that it keeps the same witty, curious and conversational voice.
Keep exactly the same facts, structure and line order, and the 2 sentence limit for the pitch.
Use the headings "المتطلبات:" and "يُفضّل:". Keep names of tools and programming languages in English.
"""

ARABIC_PROMPT_TEMPLATE = """
Here is the English posting to adapt into Arabic:

{posting}
"""


# ============================================================
# Run
# ============================================================

if __name__ == "__main__":
    load_env()

    jobs = load_jobs()
    print(f"\n  Found {len(jobs)} job brief(s) in '{JOBS_FILE}'.")

    # Build the full system prompt combining rules and style reference
    full_system_prompt = SYSTEM_PROMPT.strip() + "\n\nStyle reference:\n" + STYLE_REFERENCE.strip()

    arabic_system_prompt = full_system_prompt + "\n\n" + ARABIC_INSTRUCTION.strip()

    english, arabic = [], []
    for i, job in enumerate(jobs, start=1):
        print(f"  Processing job {i}/{len(jobs)} (English)...")
        posting = call_ai(full_system_prompt, USER_PROMPT_TEMPLATE.format(job_brief=job))
        english.append(posting)

        print(f"  Processing job {i}/{len(jobs)} (Arabic)...")
        arabic.append(call_ai(arabic_system_prompt, ARABIC_PROMPT_TEMPLATE.format(posting=posting)))

    generate_html(english, arabic)
