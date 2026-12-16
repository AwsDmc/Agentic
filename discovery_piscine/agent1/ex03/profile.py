"""
profile.py
----------
Exercise 03 — Three Profiles, One Format

The script infrastructure is already set up:
  - Reads all 3 candidate profiles from candidates.txt.
  - Runs each profile through TWO system prompts.
  - Writes both sets of cards into index.html, side by side.

Your only task: fill in the two system prompts below.

  SYSTEM_PROMPT_LABELED — your labeled format from Exercise 02,
                           applied to all 3 candidates including the
                           incomplete one.

  SYSTEM_PROMPT_PROSE   — same information, no labeled fields.
                           Your manager's legal update: plain prose only.

Write and review both prompts before running anything.
This script makes 6 API calls (3 candidates × 2 prompts).

Usage:
    python3 profile.py
"""

import os
import re
import sys

import json
import urllib.request
import urllib.error


# ============================================================
# Configuration
# ============================================================

GROQ_URL   = "https://api.groq.com/openai/v1/chat/completions"
GROQ_MODEL = "openai/gpt-oss-120b"
TEMPERATURE    = 0.3
MAX_TOKENS     = 2000

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
HTML_OUTPUT_FILE         = os.path.join(SCRIPT_DIR, "index.html")
HTML_LABELED_PLACEHOLDER = "<!-- LABELED_CARDS -->"
HTML_PROSE_PLACEHOLDER   = "<!-- PROSE_CARDS -->"
CANDIDATES_FILE          = os.path.join(SCRIPT_DIR, "candidates.txt")
CANDIDATE_SEPARATOR      = "---"

HTML_TEMPLATE = """\
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>HR Dashboard</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>

    <header class="site-header">
        <div class="header-inner">
            <p class="publication-label">Candidate Review</p>
            <h1 class="publication-name">HR Dashboard</h1>
            <p class="publication-tagline">Structured. Consistent. Reliable.</p>
        </div>
    </header>

    <main class="container">

        <h2 class="section-title">Labeled Format</h2>
        <div class="cards-grid">
            <!-- LABELED_CARDS -->
        </div>

        <h2 class="section-title">Plain Prose Format</h2>
        <div class="cards-grid">
            <!-- PROSE_CARDS -->
        </div>

    </main>

    <footer class="site-footer">
        <p>Agentic 1x0 &mdash; Follow the Rules &mdash; Discovery Piscine AI</p>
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
        print()
        print("  Open the .env file and set your real key:")
        print("    GROQ_API_KEY=your_actual_key")
        print()
        print("  Get a free key at: https://console.groq.com")
        print("  Need help? Ask a member of the organisation.")
        print()
        sys.exit(1)

    return key


# ============================================================
# Groq API call
# ============================================================

def call_ai(system_prompt: str, user_prompt: str) -> str:
    """Send a system + user prompt to the AI. Returns the response string."""
    api_key = get_api_key()

    payload = json.dumps({
        "model":    GROQ_MODEL,
        "messages": [
            {"role": "system", "content": system_prompt.strip()},
            {"role": "user",   "content": user_prompt.strip()},
        ],
        "temperature": TEMPERATURE,
        "max_tokens":  MAX_TOKENS,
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

    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            data    = json.loads(resp.read().decode("utf-8"))
            content = data["choices"][0]["message"]["content"].strip()
    except urllib.error.HTTPError as e:
        status = e.code
        body   = e.read().decode("utf-8")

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
# Read candidates from file
# ============================================================

def load_candidates(filepath: str = CANDIDATES_FILE) -> list:
    """Read profiles from candidates.txt. Returns a list of profile strings."""
    if not os.path.exists(filepath):
        print()
        print(f"  [ERROR] '{filepath}' not found.")
        print(f"  Make sure '{filepath}' is in the same folder as profile.py.")
        print(f"  If you need help, ask a member of the organisation.")
        print()
        sys.exit(1)

    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()

    raw_chunks = re.split(r'^---$', content, flags=re.MULTILINE)
    profiles = []
    for chunk in raw_chunks:
        clean_lines = [l for l in chunk.split('\n') if not l.strip().startswith('#')]
        clean = '\n'.join(clean_lines).strip()
        if clean:
            profiles.append(clean)

    if not profiles:
        print()
        print(f"  [ERROR] No candidate profiles found in '{filepath}'.")
        print()
        sys.exit(1)

    return profiles


# ============================================================
# Generate HTML and write to file
# ============================================================

def format_cards(cards: list, label_offset: int = 1) -> str:
    """Format a list of card strings into HTML <div class='card'> blocks."""
    html_cards = []
    for i, card_content in enumerate(cards, start=label_offset):
        lines = card_content.split("\n")
        formatted_lines = "\n".join(
            f"            <p>{line.strip()}</p>" if line.strip() else "            <br>"
            for line in lines
        )
        html_cards.append(
            f'        <div class="card">\n'
            f'            <div class="card-number">Candidate {i}</div>\n'
            f'{formatted_lines}\n'
            f'        </div>'
        )
    return "\n\n".join(html_cards)


def generate_html(labeled_cards: list, prose_cards: list,
                  html_file: str = HTML_OUTPUT_FILE) -> None:
    """Regenerate index.html from HTML_TEMPLATE with both sets of cards."""
    html = HTML_TEMPLATE
    html = html.replace(HTML_LABELED_PLACEHOLDER, format_cards(labeled_cards))
    html = html.replace(HTML_PROSE_PLACEHOLDER,   format_cards(prose_cards))

    with open(html_file, "w", encoding="utf-8") as f:
        f.write(html)

    print(f"  {len(labeled_cards)} labeled + {len(prose_cards)} prose cards written to '{html_file}'.")
    print(f"  Open '{html_file}' in your browser to see both versions.")
    print()


# ============================================================
# YOUR PROMPTS -- edit only this section
# ============================================================
#
# SYSTEM_PROMPT_LABELED  Same structured format as Exercise 02.
#                        Must hold for all 3 candidates, including
#                        the one with no information.
#
# SYSTEM_PROMPT_PROSE    Plain prose version. Same information,
#                        no labeled fields — legal requirement.
#
# Both prompts use USER_PROMPT_TEMPLATE below (do not change it).
# ============================================================

USER_PROMPT_TEMPLATE = """
Here is the candidate profile to summarize:

{candidate_profile}

Write a summary following the format defined in your instructions.
"""

SYSTEM_PROMPT_LABELED = """
You are an HR recruiter screening candidates for an Applicant Tracking System (ATS).
Always respond in plain text using these exact labeled fields and structure, even when a profile is incomplete, with nothing before or after:

CANDIDATE: [Full Name] — [Current or last role]
SKILLS:
- [Skill item 1]
- [Skill item 2]
- [Skill item 3]
VERDICT: [Exactly one sentence stating SHORTLIST, PASS, or HOLD and the reason.]

Rules:
- Keep the skill summary to 3 bullet points maximum (1 to 3 items), each starting with "- ".
- Write the VERDICT as a single sentence.
- Missing or "unknown" data rule: Never refuse the format, never apologize, and never invent or assume missing facts. If name or role is missing or "unknown", write "Not provided" in its place (for example: "CANDIDATE: Not provided — Role not provided"). If skills are missing or "unknown", output exactly one bullet point: "- Not provided (incomplete profile)". For an incomplete profile, set VERDICT to a single HOLD sentence stating that screening cannot proceed until a complete profile is received.
- Use plain text only: never use markdown formatting (no **, *, #, or code blocks) and never add greetings, commentary, or extra fields.
"""

SYSTEM_PROMPT_PROSE = """
You are an HR recruiter writing official candidate summaries in plain prose under a strict data-protection policy.
Always respond with a single paragraph of exactly 3 complete plain-text sentences covering the candidate in this exact order:
1. Sentence 1: State the candidate's full name and current or last role.
2. Sentence 2: Summarize up to 3 of the candidate's key skills naturally within a single sentence.
3. Sentence 3: Give a one-sentence recruiter verdict stating whether to shortlist, pass, or place the candidate on hold, along with the reason.

Rules:
- Never use field names or labels (no CANDIDATE:, SKILLS:, VERDICT:, Name:, Role:, or any colon-prefixed headers).
- Never use bullet points, numbered lists, line breaks between sentences, markdown formatting (no **, *, #, or code blocks), greetings, or extra commentary.
- Missing or "unknown" data rule: Never refuse the task, never apologize, and never invent or assume missing facts. If name, role, or skills are missing or "unknown", still write exactly 3 plain prose sentences stating naturally that the candidate's name and role were not provided, that no verified skills are available because the profile arrived incomplete, and that the application is placed on hold until a complete profile is submitted.
"""


# ============================================================
# Run
# ============================================================

if __name__ == "__main__":
    load_env()

    candidates = load_candidates()
    print(f"\n  Found {len(candidates)} candidate profile(s) in '{CANDIDATES_FILE}'.")
    print(f"  Generating labeled and prose versions ({len(candidates) * 2} API calls total)...\n")

    labeled_cards = []
    for i, profile in enumerate(candidates, start=1):
        print(f"  [Labeled] Processing candidate {i}/{len(candidates)}...")
        user_prompt = USER_PROMPT_TEMPLATE.format(candidate_profile=profile)
        labeled_cards.append(call_ai(SYSTEM_PROMPT_LABELED, user_prompt))

    prose_cards = []
    for i, profile in enumerate(candidates, start=1):
        print(f"  [Prose]   Processing candidate {i}/{len(candidates)}...")
        user_prompt = USER_PROMPT_TEMPLATE.format(candidate_profile=profile)
        prose_cards.append(call_ai(SYSTEM_PROMPT_PROSE, user_prompt))

    print()
    generate_html(labeled_cards, prose_cards)
