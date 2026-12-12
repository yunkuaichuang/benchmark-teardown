#!/usr/bin/env python3
"""benchmark-teardown CLI: teardown a post or an account folder into reusable structure.

Zero dependencies (Python 3.9+ standard library only). Bring your own key:
  LLM_API_KEY   required unless --dry-run
  LLM_BASE_URL  optional, OpenAI-compatible base (default https://api.openai.com/v1)
  LLM_MODEL     optional (default gpt-4o-mini)

Usage:
  python3 cli.py examples/sample-post.txt --mode post
  python3 cli.py path/to/posts/ --mode account
  python3 cli.py examples/sample-post.txt --dry-run   # no key, no network
"""

import argparse
import json
import os
import statistics
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PROMPT_FILES = {"post": "prompts/post-teardown.md", "account": "prompts/account-teardown.md"}
MAX_CHARS_PER_POST = 20000


def load_prompt_template(mode):
    """Extract the fenced template from prompts/<mode>-teardown.md."""
    path = ROOT / PROMPT_FILES[mode]
    text = path.read_text(encoding="utf-8", errors="replace")
    start = text.find("```text")
    end = text.rfind("```")
    if start == -1 or end <= start:
        raise SystemExit(f"error: prompt template not found in {path}")
    return text[start + len("```text"):end].strip()


def read_posts(target):
    """Return list of (name, text). Target is a .txt file or a folder of .txt files."""
    p = Path(target)
    if not p.exists():
        raise SystemExit(f"error: path not found: {target}")
    if p.is_dir():
        files = sorted(f for f in p.iterdir() if f.is_file() and f.suffix.lower() == ".txt")
        if not files:
            raise SystemExit(f"error: no .txt files in folder: {target}")
    else:
        files = [p]
    posts = []
    for f in files:
        text = f.read_text(encoding="utf-8", errors="replace").strip()
        if not text:
            print(f"warning: skipping empty file: {f.name}", file=sys.stderr)
            continue
        posts.append((f.name, text[:MAX_CHARS_PER_POST]))
    if not posts:
        raise SystemExit("error: no non-empty input found")
    return posts


def compute_stats(posts):
    """Local rule-based stats. The model quotes these; it never invents numbers."""
    lengths = [len(t) for _, t in posts]
    para_counts = [len([x for x in t.split("\n\n") if x.strip()]) for _, t in posts]
    lines = [
        f"posts: {len(posts)}",
        f"chars per post: median {int(statistics.median(lengths))}, "
        f"min {min(lengths)}, max {max(lengths)}",
        f"paragraphs per post: median {statistics.median(para_counts)}",
    ]
    if len(posts) >= 3:
        med = statistics.median(lengths)
        longest = max(posts, key=lambda x: len(x[1]))
        if med:
            lines.append(
                f"longest post: {longest[0]} ({len(longest[1])} chars, "
                f"{len(longest[1]) / med:.1f}x the median length)"
            )
    return "\n".join(lines)


def build_prompt(mode, posts):
    template = load_prompt_template(mode)
    stats = compute_stats(posts)
    if mode == "post":
        if len(posts) > 1:
            print("warning: --mode post with multiple files; using the first only. "
                  "Use --mode account for a set.", file=sys.stderr)
        return template.replace("{{stats}}", stats).replace("{{post_text}}", posts[0][1])
    joined = "\n\n---\n\n".join(f"[{name}]\n{text}" for name, text in posts)
    return template.replace("{{stats}}", stats).replace("{{posts_text}}", joined)


def load_dotenv():
    """Load KEY=VALUE lines from ./.env into os.environ (existing env wins)."""
    env_file = Path.cwd() / ".env"
    if not env_file.is_file():
        return
    for line in env_file.read_text(encoding="utf-8", errors="replace").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, _, value = line.partition("=")
        os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


def call_llm(prompt):
    load_dotenv()
    api_key = os.environ.get("LLM_API_KEY", "").strip()
    if not api_key:
        raise SystemExit(
            "error: LLM_API_KEY is not set. Export your own key, e.g.\n"
            '  export LLM_API_KEY="your-key-here"\n'
            "or run with --dry-run to preview the prompt offline."
        )
    base_url = os.environ.get("LLM_BASE_URL", "https://api.openai.com/v1").rstrip("/")
    model = os.environ.get("LLM_MODEL", "gpt-4o-mini")
    payload = json.dumps({
        "model": model,
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0.4,
    }).encode("utf-8")
    req = urllib.request.Request(
        base_url + "/chat/completions",
        data=payload,
        headers={"Content-Type": "application/json",
                 "Authorization": f"Bearer {api_key}"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=180) as resp:
            data = json.loads(resp.read().decode("utf-8", errors="replace"))
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", errors="replace")[:500]
        raise SystemExit(f"error: API returned HTTP {e.code}: {body}")
    except urllib.error.URLError as e:
        raise SystemExit(f"error: could not reach {base_url}: {e.reason}")
    try:
        return data["choices"][0]["message"]["content"]
    except (KeyError, IndexError, TypeError):
        raise SystemExit(f"error: unexpected API response shape: {str(data)[:500]}")


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Teardown a viral post or an account folder into reusable structure.")
    parser.add_argument("target", help="a .txt post file, or a folder of .txt posts (account mode)")
    parser.add_argument("--mode", choices=["post", "account"], default="post")
    parser.add_argument("--dry-run", action="store_true",
                        help="print local stats and the assembled prompt; no key, no network")
    parser.add_argument("-o", "--output", help="write the report to this file instead of stdout")
    args = parser.parse_args(argv)

    posts = read_posts(args.target)
    if args.mode == "account" and len(posts) < 5:
        print(f"note: only {len(posts)} post(s); conclusions will be downgraded "
              "in the report header.", file=sys.stderr)
    prompt = build_prompt(args.mode, posts)

    if args.dry_run:
        print(prompt)
        return 0

    report = call_llm(prompt)
    if args.output:
        Path(args.output).write_text(report, encoding="utf-8")
        print(f"wrote {args.output}", file=sys.stderr)
    else:
        print(report)
    return 0


if __name__ == "__main__":
    sys.exit(main())
