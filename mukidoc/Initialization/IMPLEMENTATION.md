---
trust: VERIFIED
---
# Initialization IMPLEMENTATION

1. Initialization has only one implementation, the script; the Skill only calls the script. So the logic lives only in the script, and the Skill is responsible for determining the target directory, calling the script and relaying the result.
2. The Skill is self-contained: `skills/mukidoc-init/` contains `SKILL.md`, the script and the bundled protocol, and uses only the Python standard library.
3. The protocol bundled in the Skill is a copy of the root `MUKIDOC_PROTOCOL.md` and is not edited by hand: after changing the protocol, run `scripts/sync_skill_assets.py` to sync it, and only then is the protocol in the Skill updated.
