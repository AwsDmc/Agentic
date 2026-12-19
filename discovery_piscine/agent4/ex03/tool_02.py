"""
tool_02.py
----------
Flashcard & Quiz Generator — Agentic 4x0 (Make It Yours)

Converts a study summary (such as the output from tool_01.py), raw topic
notes, or a .txt/.md file into active-recall Q&A flashcards using the
task_02.md specification, prints the result, and injects formatted cards
into dashboard/index.html between the TOOL_02_OUTPUT markers.
"""

import html as html_lib
import json
import os
import re
import sys
import urllib.error
import urllib.request
from datetime import datetime


# ============================================================
# Configuration
# ============================================================

GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"
GROQ_MODEL = "openai/gpt-oss-120b"
TEMPERATURE = 0.45
MAX_TOKENS = 1500

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
HTML_OUTPUT_FILE = os.path.join(SCRIPT_DIR, "dashboard", "index.html")
TOOL_SECTION = "TOOL_02_OUTPUT"


# ============================================================
# System Prompt (derived from task_02.md)
# ============================================================

SYSTEM_PROMPT = """
You are an active-recall flashcard generator for students.
Your job is to turn study notes or a summary into a numbered set of
question-and-answer flashcards.

Output format (plain text, exact structure):
Q1: <concise question>
A1: <clear, direct answer in 1 to 2 sentences>

Q2: <concise question>
A2: <clear, direct answer in 1 to 2 sentences>

(continue up to the requested number of flashcards)

Review Tip: <1 sentence highlighting the single concept easiest to confuse in this set>

Rules:
- Base every question and answer strictly on facts present in the input text.
- Never invent extra trivia, definitions, or examples.
- Do not write yes/no questions; require recalling a specific concept, difference, or process.
- Keep each answer under 35 words.
- Avoid repeating the same fact across multiple flashcards.
- Always respond in the same language as the input.
- Do not include greetings, sign-offs, Markdown code fences, or preamble text.
- Start directly with "Q1:".
- Keep the entire response under 280 words.
"""


# ============================================================
# Load .env
# ============================================================

def load_env() -> None:
    parent_dir = os.path.dirname(SCRIPT_DIR)
    candidates = [
        os.path.join(SCRIPT_DIR, ".env"),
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
        print("  Create a .env file in this folder (or its parent) with:")
        print("  GROQ_API_KEY=your_key_here")
        print()
        sys.exit(1)

    with open(filepath, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, value = line.split("=", 1)
            os.environ[key.strip()] = value.strip()


# ============================================================
# Validate API key
# ============================================================

def get_api_key() -> str:
    key = os.environ.get("GROQ_API_KEY", "").strip()
    if not key or key == "your_key_here":
        print()
        print("  [ERROR] GROQ_API_KEY is missing or still set to the placeholder.")
        print("  Open .env and set your real key.")
        print("  Get a free key at: https://console.groq.com")
        print()
        sys.exit(1)
    return key


# ============================================================
# Call the AI
# ============================================================

def call_ai(system_prompt: str, user_prompt: str) -> str:
    api_key = get_api_key()

    payload = json.dumps({
        "model": GROQ_MODEL,
        "messages": [
            {"role": "system", "content": system_prompt.strip()},
            {"role": "user", "content": user_prompt.strip()},
        ],
        "temperature": TEMPERATURE,
        "max_tokens": MAX_TOKENS,
    }).encode("utf-8")

    req = urllib.request.Request(
        GROQ_URL,
        data=payload,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "User-Agent": "python-urllib/3",
        },
    )

    print()
    print("  Generating flashcards...")

    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            content = data["choices"][0]["message"]["content"].strip()
    except urllib.error.HTTPError as e:
        status = e.code
        body = e.read().decode("utf-8")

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
# Format flashcards as safe HTML
# ============================================================

def format_flashcards_html(content: str) -> str:
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")
    parts = [f'        <p class="output-meta">Last updated: {timestamp}</p>']
    card_open = False

    for raw_line in content.splitlines():
        line = raw_line.strip()
        if not line:
            continue

        if re.match(r"^Q\d+\s*:", line):
            if card_open:
                parts.append("        </div>")
            label, text = line.split(":", 1)
            parts.append('        <div class="flashcard-item">')
            parts.append(
                f'          <p class="flashcard-q"><strong>{html_lib.escape(label.strip())}:</strong> '
                f"{html_lib.escape(text.strip())}</p>"
            )
            card_open = True
        elif re.match(r"^A\d+\s*:", line):
            label, text = line.split(":", 1)
            parts.append(
                f'          <p class="flashcard-a"><strong>{html_lib.escape(label.strip())}:</strong> '
                f"{html_lib.escape(text.strip())}</p>"
            )
            if card_open:
                parts.append("        </div>")
                card_open = False
        elif line.startswith("Review Tip:"):
            if card_open:
                parts.append("        </div>")
                card_open = False
            tip = line.split(":", 1)[1].strip()
            parts.append(
                f'        <p class="review-tip"><strong>Review Tip:</strong> {html_lib.escape(tip)}</p>'
            )
        else:
            if card_open:
                parts.append("        </div>")
                card_open = False
            parts.append(f"        <p>{html_lib.escape(line)}</p>")

    if card_open:
        parts.append("        </div>")

    return "\n".join(parts)


# ============================================================
# Inject output into dashboard (re-runnable: keeps markers)
# ============================================================

def inject_into_dashboard(content: str) -> None:
    start_tag = f"<!-- {TOOL_SECTION}_START -->"
    end_tag = f"<!-- {TOOL_SECTION}_END -->"

    if not os.path.exists(HTML_OUTPUT_FILE):
        print(f"  [INFO] '{HTML_OUTPUT_FILE}' not found — skipping dashboard injection.")
        return

    with open(HTML_OUTPUT_FILE, "r", encoding="utf-8") as f:
        page_html = f.read()

    if start_tag not in page_html or end_tag not in page_html:
        print()
        print(f"  [ERROR] Markers '{start_tag}' / '{end_tag}' not found in {HTML_OUTPUT_FILE}.")
        print(f"  Check that TOOL_SECTION matches the marker name in your dashboard card.")
        print()
        sys.exit(1)

    formatted_html = format_flashcards_html(content)
    replacement = f"{start_tag}\n{formatted_html}\n        {end_tag}"
    new_html = re.sub(
        rf"{re.escape(start_tag)}.*?{re.escape(end_tag)}",
        lambda _: replacement,
        page_html,
        flags=re.DOTALL,
    )

    with open(HTML_OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(new_html)

    print(f"  Output injected into '{HTML_OUTPUT_FILE}'.")


# ============================================================
# Get input from the user (file or multi-line paste + count)
# ============================================================

def get_multiline_input(prompt: str) -> str:
    print(f"\n  {prompt}")
    print("  (Press Enter twice on a blank line when done.)\n")
    lines = []
    prev_empty = False
    while True:
        try:
            line = input()
            if line == "" and prev_empty:
                break
            prev_empty = (line == "")
            lines.append(line)
        except EOFError:
            break
    return "\n".join(lines).strip()


def get_flashcard_input() -> tuple[str, int]:
    print("\n=== Flashcard & Quiz Generator (Tool 02) ===")
    print("  1) Paste study summary or notes directly")
    print("  2) Read notes from a .txt or .md file")
    choice = input("\n  Choose input mode [1/2] (default 1): ").strip() or "1"

    if choice == "2":
        path = input("  Enter file path: ").strip().strip('"').strip("'")
        if not os.path.exists(path):
            print(f"\n  [ERROR] File not found: {path}\n")
            sys.exit(1)
        with open(path, "r", encoding="utf-8") as f:
            text = f.read().strip()
    else:
        text = get_multiline_input("Paste your study summary or topic notes below:")

    if not text:
        print("\n  [ERROR] Input cannot be empty.\n")
        sys.exit(1)

    raw_count = input("\n  How many flashcards? [3-10] (default 5): ").strip() or "5"
    try:
        count = max(3, min(10, int(raw_count)))
    except ValueError:
        print("  [INFO] Invalid number entered; defaulting to 5 flashcards.")
        count = 5

    return text, count


# ============================================================
# Run
# ============================================================

if __name__ == "__main__":
    load_env()
    notes_text, card_count = get_flashcard_input()

    user_prompt = f"""
Generate exactly {card_count} active-recall flashcards from the text below,
followed by one Review Tip line.

Input:
{notes_text}
"""

    result = call_ai(SYSTEM_PROMPT, user_prompt)
    print(result)
    print()
    inject_into_dashboard(result)
