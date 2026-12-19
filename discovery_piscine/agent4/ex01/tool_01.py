"""
tool_01.py
----------
Study & Lecture Note Summarizer — Agentic 4x0 (Make It Yours)

Reads raw lecture notes, article text, or documentation (from multi-line
terminal input or a .txt/.md file), calls the Groq API using the task_01.md
specification, prints a structured study sheet, and injects the formatted
result into dashboard/index.html between the TOOL_01_OUTPUT markers.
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
TEMPERATURE = 0.4
MAX_TOKENS = 1500

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
HTML_OUTPUT_FILE = os.path.join(SCRIPT_DIR, "dashboard", "index.html")
TOOL_SECTION = "TOOL_01_OUTPUT"


# ============================================================
# System Prompt (derived from task_01.md)
# ============================================================

SYSTEM_PROMPT = """
You are a concise, accurate study assistant.
Your job is to convert raw lecture notes, articles, or documentation into a
structured plain-text study sheet with exactly four labeled sections:

Core Idea:
(1 to 2 sentences summarizing the main concept.)

Key Takeaways:
- (3 to 5 concise bullet points, each under 25 words.)

Action Items:
- (1 to 3 concrete things to practice, build, or review next.)

Self-Test Questions:
1. (3 short recall questions based strictly on the input text.)

Rules:
- Never invent facts, definitions, or examples that are not in the input text.
- If a section lacks enough detail in the input, write "Not specified in the provided notes."
- Always respond in the same language as the input.
- Do not include greetings, sign-offs, Markdown code fences, or preamble text.
- Start directly with "Core Idea:".
- Keep the entire response under 220 words.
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
    print("  Sending your notes to the AI...")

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
# Format AI output as safe HTML
# ============================================================

def format_study_sheet_html(content: str) -> str:
    section_headers = {
        "Core Idea:",
        "Key Takeaways:",
        "Action Items:",
        "Self-Test Questions:",
    }
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")
    parts = [f'        <p class="output-meta">Last updated: {timestamp}</p>']
    in_list = None  # "ul" or "ol"

    def close_list() -> None:
        nonlocal in_list
        if in_list:
            parts.append(f"        </{in_list}>")
            in_list = None

    for raw_line in content.splitlines():
        line = raw_line.strip()
        if not line:
            close_list()
            continue

        clean_heading = line.replace("**", "").strip()
        if clean_heading in section_headers:
            close_list()
            parts.append(f'        <h4 class="out-heading">{html_lib.escape(clean_heading)}</h4>')
        elif re.match(r"^[-*•]\s+", line):
            if in_list != "ul":
                close_list()
                parts.append('        <ul class="out-list">')
                in_list = "ul"
            item = re.sub(r"^[-*•]\s+", "", line)
            parts.append(f"          <li>{html_lib.escape(item)}</li>")
        elif re.match(r"^\d+[.)]\s+", line):
            if in_list != "ol":
                close_list()
                parts.append('        <ol class="out-list">')
                in_list = "ol"
            item = re.sub(r"^\d+[.)]\s+", "", line)
            parts.append(f"          <li>{html_lib.escape(item)}</li>")
        else:
            close_list()
            parts.append(f"        <p>{html_lib.escape(line)}</p>")

    close_list()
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

    formatted_html = format_study_sheet_html(content)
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
# Get input from the user (file or multi-line paste)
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


def get_notes_input() -> str:
    print("\n=== Study & Lecture Note Summarizer (Tool 01) ===")
    print("  1) Paste raw notes directly")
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
        text = get_multiline_input("Paste your lecture notes or article text below:")

    if not text:
        print("\n  [ERROR] Input cannot be empty.\n")
        sys.exit(1)

    return text


# ============================================================
# Run
# ============================================================

if __name__ == "__main__":
    load_env()
    notes_text = get_notes_input()

    user_prompt = f"""
Summarize the following raw notes into the exact four-section study sheet format.

Input:
{notes_text}
"""

    result = call_ai(SYSTEM_PROMPT, user_prompt)
    print(result)
    print()
    inject_into_dashboard(result)
