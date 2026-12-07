#!/usr/bin/env python3
"""Build a minimal MukiDoc skeleton for a project.

Usage: python3 init_mukidoc.py <project directory>

Steps:
1. Check whether MukiDoc already exists in the project: if it does, do not initialize.
2. Place the bundled MUKIDOC_PROTOCOL.md in the root.
3. Reference the protocol in AGENTS.md: if there is none, create it from the template; if there is one, insert the statement and protocol reference at the beginning.
4. Create the four Core Context documents under mukidoc/, with only a title each, trust level DRAFT.
5. Check whether MukiDoc is complete.
"""

import re
import sys
from pathlib import Path

PROTOCOL = "MUKIDOC_PROTOCOL.md"
AGENTS = "AGENTS.md"
DOC_ROOT = "mukidoc"
BUNDLED_PROTOCOL = Path(__file__).resolve().parent.parent / "assets" / PROTOCOL
VERSION = re.compile(r"^MukiDoc (\d+\.\d+\.\d+)$", re.MULTILINE)

REFERENCE = (
    "This project uses MukiDoc: the developer's intent is recorded in `mukidoc/`; "
    "read the protocol `MUKIDOC_PROTOCOL.md` first. "
    "If you have already read the same protocol, do not read it again."
)
AGENTS_TEMPLATE = "# AGENTS\n\n" + REFERENCE + "\n"

CORE_CONTEXT = {
    "OVERVIEW.md": "Overview",
    "PHILOSOPHY.md": "Philosophy",
    "ARCHITECTURE.md": "Architecture",
    "ROADMAP.md": "Roadmap",
}


class InitError(Exception):
    pass


def skeleton(title):
    return f"---\ntrust: DRAFT\n---\n# {title}\n"


def protocol_version(text):
    versions = VERSION.findall(text)
    return versions[0] if len(versions) == 1 else None


def load_protocol():
    if not BUNDLED_PROTOCOL.is_file():
        raise InitError(f"bundled protocol not found: {BUNDLED_PROTOCOL}")
    data = BUNDLED_PROTOCOL.read_bytes()
    version = protocol_version(data.decode("utf-8"))
    if version is None:
        raise InitError("the bundled protocol has no single version line (MukiDoc X.Y.Z)")
    return data, version


def insert_reference(text):
    """Insert the reference at the beginning of AGENTS.md: after the first line if it is a level-1 heading, otherwise at the very top."""
    lines = text.splitlines(keepends=True)
    if lines and lines[0].startswith("# "):
        head = lines[0] if lines[0].endswith("\n") else lines[0] + "\n"
        rest = "".join(lines[1:]).lstrip("\n")
        return head + "\n" + REFERENCE + "\n" + ("\n" + rest if rest else "")
    return REFERENCE + "\n" + ("\n" + text if text else "")


def check_existing(root):
    found = []
    protocol = root / PROTOCOL
    if protocol.exists():
        note = PROTOCOL
        if protocol.is_file():
            version = protocol_version(protocol.read_text(encoding="utf-8", errors="replace"))
            if version:
                note += f" (version {version})"
        found.append(note)
    if (root / DOC_ROOT).exists():
        found.append(f"{DOC_ROOT}/")
    return found


def verify(root, protocol_data):
    problems = []
    for name in CORE_CONTEXT:
        path = root / DOC_ROOT / name
        if not path.is_file():
            problems.append(f"{DOC_ROOT}/{name} is missing")
        elif not path.read_text(encoding="utf-8").startswith("---\ntrust: DRAFT\n---\n"):
            problems.append(f"the trust level of {DOC_ROOT}/{name} is not DRAFT")
    protocol = root / PROTOCOL
    if not protocol.is_file() or protocol.read_bytes() != protocol_data:
        problems.append(f"{PROTOCOL} differs from the bundled protocol")
    agents = root / AGENTS
    if not agents.is_file() or REFERENCE not in agents.read_text(encoding="utf-8"):
        problems.append(f"{AGENTS} has no protocol reference")
    return problems


def initialize(target):
    root = Path(target).expanduser().resolve()
    if not root.is_dir():
        raise InitError(f"project directory does not exist: {root}")
    protocol_data, version = load_protocol()

    # 1. Check everything first; if any check fails, write nothing.
    found = check_existing(root)
    if found:
        raise InitError("MukiDoc already exists in the project; not initializing. Found: " + ", ".join(found))
    agents = root / AGENTS
    if agents.exists() and not agents.is_file():
        raise InitError(f"{AGENTS} exists but is not a file")
    agents_text = agents.read_text(encoding="utf-8") if agents.exists() else None

    written = []
    try:
        # 4. Core Context
        (root / DOC_ROOT).mkdir()
        for name, title in CORE_CONTEXT.items():
            (root / DOC_ROOT / name).write_text(skeleton(title), encoding="utf-8")
            written.append(f"{DOC_ROOT}/{name}")
        # 2. Protocol
        (root / PROTOCOL).write_bytes(protocol_data)
        written.append(PROTOCOL)
        # 3. AGENTS.md
        if agents_text is None:
            agents.write_text(AGENTS_TEMPLATE, encoding="utf-8")
            agents_note = f"created {AGENTS}"
        else:
            agents.write_text(insert_reference(agents_text), encoding="utf-8")
            agents_note = f"inserted the protocol reference at the beginning of the existing {AGENTS}"
        written.append(AGENTS)
    except OSError as error:
        raise InitError(f"error while writing: {error}. Written: {', '.join(written) or 'nothing'}; not rolled back") from error

    # 5. Completeness check
    problems = verify(root, protocol_data)
    if problems:
        raise InitError("completeness check failed: " + "; ".join(problems) + f". Written: {', '.join(written)}")

    lines = [
        f"Initialized MukiDoc {version} for {root}:",
        f"- placed {PROTOCOL}",
        f"- {agents_note}",
        f"- created " + ", ".join(n.removesuffix('.md') for n in CORE_CONTEXT) + f" under {DOC_ROOT}/, trust level DRAFT",
        "- completeness check passed",
    ]
    claude = root / "CLAUDE.md"
    if not (claude.is_file() and AGENTS in claude.read_text(encoding="utf-8", errors="replace")):
        lines.append(f"Note: Claude Code reads CLAUDE.md by default, not {AGENTS}; if you use Claude Code, have CLAUDE.md reference {AGENTS}.")
    return "\n".join(lines)


def main(argv):
    if len(argv) != 2 or argv[1] in ("-h", "--help"):
        print(__doc__.strip())
        return 0 if len(argv) == 2 else 2
    try:
        print(initialize(argv[1]))
    except InitError as error:
        print(f"Initialization not completed: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
