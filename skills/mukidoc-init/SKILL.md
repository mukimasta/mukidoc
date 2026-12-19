---
name: mukidoc-init
description: Initialize MukiDoc for a project: place the protocol MUKIDOC_PROTOCOL.md, reference it in AGENTS.md, create the four Core Context skeleton documents under mukidoc/, create the optional information/ directory, and initialize Git if needed. Use when the user asks to initialize or adopt MukiDoc; not for filling in document content, updating an existing MukiDoc or migrating old versions.
---

# MukiDoc Initialization

Initialization is done only by the bundled script. Do not generate or rewrite the protocol, AGENTS.md or the skeleton documents yourself: running the script directly and initializing through an Agent must give exactly the same result.

1. Determine the target project directory: if the user means the current project, use the current working directory; if it is ambiguous, ask first. Do not treat this Skill's own directory as the project directory.
2. Run the script in the same directory as this SKILL.md with absolute paths (requires Python 3.9 or later):

   ```sh
   python3 /absolute/path/to/mukidoc-init/scripts/init_mukidoc.py /absolute/path/to/project
   ```

3. Relay the script's output to the user (including notes about any newly created `information/` directory and Git repository, mentioning that they can be deleted if not needed).

When the script finds MukiDoc already in the project (`MUKIDOC_PROTOCOL.md` or `mukidoc/` in the root), it refuses to initialize. Tell the user truthfully what was found; do not delete the existing files and rerun, and do not fill things in by hand.

Initialization only builds the skeleton: the four documents have only titles and their trust level is DRAFT. Do not describe the project documents as written. The content is written afterwards by the developer, or proposed by the Agent after discussing with the developer.
