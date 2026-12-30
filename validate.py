"""Offline release checks. From a clean starter checkout run python3 -B validate.py."""

import re
import subprocess
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parent
HARNESS = ROOT / "harness"
JOBS = 17


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read(path):
    return path.read_text(encoding="utf-8")


def check_queue():
    queue = HARNESS / "issues"
    require(not queue.is_symlink(), "Expected an absent or empty local issue directory.")
    if queue.exists():
        # Do not open, print or modify any private record.
        require(all(p.name in {".gitkeep", ".gitignore"} for p in queue.iterdir()),
                "Private queue entries found. Validate a clean starter copy instead.")
    print("OK  No issue records in the starter queue.")


def check_links():
    # The starter uses inline links. Ignore web URLs, code samples and hidden folders.
    count = 0
    for path in ROOT.rglob("*.md"):
        if any(p.startswith(".") for p in path.relative_to(ROOT).parts):
            continue
        text = re.sub(r"(?ms)^~~~.*?^~~~|^```.*?^```|`[^`\n]*`", "", read(path))
        for link in re.findall(r"\]\((<[^>]+>|[^)\s]+)(?:\s+\"[^\"]*\")?\)", text):
            url = urlsplit(link.strip("<>"))
            if url.scheme or url.netloc:
                continue
            target = (path.parent / unquote(url.path)).resolve() if url.path else path
            label = f"{path.relative_to(ROOT)} links to {link}"
            require(target.is_relative_to(ROOT) and target.exists(), f"Broken link: {label}")
            if url.fragment and target.suffix == ".md":
                headings = re.findall(r"^#{1,6}\s+(.+)$", read(target), re.M)
                anchors = [re.sub(r"[^\w -]", "", h.lower()).strip().replace(" ", "-")
                           for h in headings]
                require(unquote(url.fragment) in anchors, f"Unknown heading: {label}")
            count += 1
    print(f"OK  {count} local Markdown links resolved.")


def check_index():
    index = read(HARNESS / "README.md").partition("## Prompt index")[2]
    entries = re.findall(r"^- \[[^\]]+\]\(prompts/([\w-]+)\.md\)", index, re.M)
    files = {p.stem for p in (HARNESS / "prompts").glob("*.md")}
    require(len(entries) == len(set(entries)) == JOBS and set(entries) == files,
            f"Expected {JOBS} distinct index entries matching the prompt files.")
    versions = {}
    for job in entries:
        text = read(HARNESS / "prompts" / (job + ".md"))
        match = re.search(r"^`([\w-]+)` · (v[\d.]+) ", text, re.M)
        require(match and match[1] == job, f"Invalid prompt ID or version for {job}.")
        versions[job] = match[2]
    print(f"OK  {JOBS} indexed jobs match their files and IDs.")
    return versions


class Picker(HTMLParser):
    """Collect selector labels and rendered section text without running JavaScript."""

    def __init__(self):
        super().__init__()
        self.options = {}
        self.cards = {}
        self.current = None

    def handle_starttag(self, tag, attrs):
        props = dict(attrs)
        if tag in ("option", "section"):
            group = self.cards if tag == "section" else self.options
            key = props.get("id" if tag == "section" else "value")
            require(key and key not in group, f"Missing or duplicated {tag} ID.")
            self.current = group[key] = []

    def handle_endtag(self, tag):
        if tag in ("option", "section"):
            self.current = None

    def handle_data(self, text):
        if self.current is not None:
            self.current.append(text)


def check_picker(versions):
    picker = Picker()
    picker.feed(read(ROOT / "AI-Harness-Prompts.html"))
    picker.close()
    require(len(picker.options) == JOBS + 1 and "0" in picker.options
            and {"card" + n for n in picker.options} == set(picker.cards),
            "Each picker option must lead to one builder or job section.")
    title = read(ROOT / "Build-My-AI-Harness.md").splitlines()[0].lstrip("# ")
    require(title in " ".join(picker.cards["card0"]), "Missing builder in picker.")
    seen = set()
    # Regression checks for accidentally including the file-based write procedures.
    blocked = ("draft only unless", "with explicit filing authority", "issue workflow",
               "with explicit repair", "with separate update authority", "allow limited writes")
    for number, option in picker.options.items():
        if number == "0":
            continue
        text = " ".join(" ".join(picker.cards["card" + number]).split())
        label = "".join(option).strip()
        header = re.match(re.escape(label) + r" ([\w-]+) · (v[\d.]+) ", text)
        require(header and versions.get(header[1]) == header[2] and header[1] not in seen,
                f"Picker title, job ID or version mismatch: {label}")
        job = header[1]
        seen.add(job)
        require("This chat is read-only." in text and "No filing, editing, testing" in text
                and not any(term in text.lower() for term in blocked),
                f"Check read-only chat rules for {job}.")
        if job in {"capture-issue", "complete-issue"}:
            require("Chat only. Return a draft." in text and "Chat issue template" in text,
                    f"Expected the draft-only chat variant of {job}.")
    print(f"OK  Picker contains a builder and {len(seen)} read-only chat jobs (static check).")


def run(relative, *, report=False):
    script = HARNESS / relative
    args = [sys.executable, "-B", "-E", "-s", "-X", "utf8"]
    if report:
        # Keep stdout LF even on Windows. Compare bytes without stripping whitespace.
        args += ["-c", "import runpy, sys\nsys.stdout.reconfigure(newline='\\n')\n"
                 "runpy.run_path('report.py', run_name='__main__')"]
    else:
        args.append(script.name)
    result = subprocess.run(args, cwd=script.parent, capture_output=True)
    if result.returncode:
        raise ValueError(f"{relative} failed.\n" +
                         (result.stderr or result.stdout).decode("utf-8", "replace").strip())
    if report:
        require(result.stdout == (script.parent / "receipt.json").read_bytes(),
                "Generated receipt differs from the saved bytes. Check the inputs and line endings.")
        print("OK  The generated receipt matches the saved file byte for byte.")
    else:
        print(f"OK  {relative} passed.")


def main():
    check_queue()
    check_links()
    check_picker(check_index())
    run("demo/report.py", report=True)
    run("demo/verify.py")
    run("demo/test_demo.py")
    run("examples/midnight/replay.py")
    print("All offline checks passed.")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError) as error:
        raise SystemExit(f"FAILED  {error}") from None
