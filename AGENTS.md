# AGENTS

This project keeps its long-term context with MukiDoc. Read the protocol in MUKIDOC_PROTOCOL.md first.

## This project

- This repository is the English translation of MukiDoc. The Chinese repository mukidoc-zh is the only source (DECISION 8): content is not changed here directly; after each Chinese release, the translation is synced as a whole, and the commit message names the corresponding Chinese version and commit.
- The root `MUKIDOC_PROTOCOL.md` is both the protocol this project follows and the authoritative protocol shipped to other projects.
- When the protocol changes, bump the version marker in `MUKIDOC_PROTOCOL.md` first, then run `python3 scripts/sync_skill_assets.py` to export it into the Skill. Before committing, run `python3 scripts/sync_skill_assets.py --check` and `python3 -B -m unittest discover -s tests -v`.
