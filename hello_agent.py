import os
from datetime import datetime
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()

PROJECT_DIR = Path(__file__).resolve().parent
OUT_DIR = PROJECT_DIR / "out"
OUT_DIR.mkdir(exist_ok=True)

def local_agent(task: str) -> Path:
    """A minimal 'agent' that performs an action: writes a plan to a file."""
    ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    content = f"""# Hello Agent ✅
Time: {ts}

Task: {task}

Plan:
1) Confirm environment works (venv + python)
2) Write an output file to ./out
3) (Optional) Call an LLM API if OPENAI_API_KEY is set
"""
    out_file = OUT_DIR / "hello_agent_output.md"
    out_file.write_text(content, encoding="utf-8")
    return out_file

def optional_llm_ping() -> str:
    """Optional: quick API ping (only runs if OPENAI_API_KEY exists)."""
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return "Skipped LLM ping (no OPENAI_API_KEY found)."

    import requests
    # Minimal connectivity check: list models endpoint (doesn't generate text).
    r = requests.get(
        "https://api.openai.com/v1/models",
        headers={"Authorization": f"Bearer {api_key}"},
        timeout=20,
    )
    if r.status_code == 200:
        return "LLM ping OK (models endpoint reachable)."
    return f"LLM ping failed: {r.status_code} {r.text[:200]}"

if __name__ == "__main__":
    task = "Create a tiny 'hello agent' artifact and prove my setup works."
    output_path = local_agent(task)
    print(f"[Local Agent] Wrote: {output_path}")

    ping_result = optional_llm_ping()
    print(f"[Optional LLM] {ping_result}")
