"""Rebuild the problem table in README.md from the day_*.py files.

Usage: python update_readme.py
"""

import re
from pathlib import Path

ROOT = Path(__file__).parent
README = ROOT / "README.md"
START = "<!-- PROBLEMS:START -->"
END = "<!-- PROBLEMS:END -->"

# Only for files whose docstring has no "Day NN: Title" line
TITLES = {
    3: "Longest Substring Without Repeating Characters",
}


def read_problem(path):
    """Return (day, title, leetcode_url) for one solution file."""
    day = int(re.match(r"day_(\d+)", path.name).group(1))
    text = path.read_text(encoding="utf-8")

    heading = re.search(r"^Day\s*\d+\s*[:\-–—]\s*(.+)$", text, re.MULTILINE)
    if heading:
        # drop a trailing "(LeetCode 424)"
        title = re.sub(r"\s*\(LeetCode.*?\)", "", heading.group(1)).strip()
    else:
        fallback = path.stem.split("_", 2)[2].replace("_", " ").title()
        title = TITLES.get(day, fallback)

    url = re.search(r"https://leetcode\.com/problems/[\w-]+/?", text)
    if url:
        link = url.group(0)
    else:
        # LeetCode URLs are the title in lowercase, joined by hyphens
        slug = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
        link = f"https://leetcode.com/problems/{slug}/"

    return day, title, link


def build_table(problems):
    lines = [
        f"**Solved: {len(problems)} / 100**",
        "",
        "| Day | Problem | Solution |",
        "|----:|---------|----------|",
    ]
    for day, title, link, filename in problems:
        lines.append(f"| {day} | [{title}]({link}) | [code]({filename}) |")
    return "\n".join(lines)


def main():
    files = ROOT.glob("day_*.py")
    problems = sorted((*read_problem(f), f.name) for f in files)
    block = f"{START}\n{build_table(problems)}\n{END}"

    readme = README.read_text(encoding="utf-8")
    if START in readme and END in readme:
        pattern = re.escape(START) + r".*?" + re.escape(END)
        readme = re.sub(pattern, lambda _: block, readme, flags=re.DOTALL)
    else:
        # first run: add a new section at the bottom
        readme = f"{readme.rstrip()}\n\n## Problems\n\n{block}\n"

    README.write_text(readme, encoding="utf-8")
    print(f"README updated with {len(problems)} problems.")


if __name__ == "__main__":
    main()
