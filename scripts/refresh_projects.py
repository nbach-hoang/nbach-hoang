"""Update the project list from the public project summaries."""
from pathlib import Path
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]
PROJECTS = [
    ("ESOL solubility benchmark", "esol-aqueous-solubility-reproduction"),
    ("SMILES Molecular Matcher", "smiles-molecular-matcher"),
]
START = "<!-- projects:start -->"
END = "<!-- projects:end -->"


def summary(repo):
    url = f"https://raw.githubusercontent.com/nbach-hoang/{repo}/main/profile-summary.md"
    with urlopen(url, timeout=20) as response:
        line = response.read(4096).decode("utf-8").strip()
    if not line or len(line) > 1000 or len(line.splitlines()) != 1 or "<" in line:
        raise ValueError(f"Expected a single Markdown paragraph from {repo}")
    return line


def refresh():
    readme = ROOT / "README.md"
    original = readme.read_text(encoding="utf-8")
    if original.count(START) != 1 or original.count(END) != 1 or original.index(START) > original.index(END):
        raise ValueError("Expected exactly one project list in README.md")
    lines = [START]
    for title, repo in PROJECTS:
        lines.append(f"- [{title}](https://github.com/nbach-hoang/{repo}) — {summary(repo)}")
    lines.append(END)
    updated = original[:original.index(START)] + "\n".join(lines) + original[original.index(END) + len(END):]
    if updated != original:
        readme.write_text(updated, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    refresh()
