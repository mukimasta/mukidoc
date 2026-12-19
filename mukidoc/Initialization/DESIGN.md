---
trust: VERIFIED
---
# Initialization DESIGN

Initialization builds a minimal MukiDoc skeleton for a project. It can be done by an Agent running the initialization Skill, or by the developer running the initialization script directly.

Steps of initialization:

1. Check whether MukiDoc already exists in the project: if it does, do not initialize.
2. Place the bundled `MUKIDOC_PROTOCOL.md` in the root.
3. Reference the protocol in the root `AGENTS.md`: if there is none, create it from the template; if there is one, insert at the beginning the statement that the project uses MukiDoc and the protocol reference.
4. Create the four Core Context documents under `mukidoc/`: OVERVIEW, PHILOSOPHY, ARCHITECTURE, ROADMAP, with only a title each, and mark their trust level as DRAFT.
5. Create the optional `information/` directory in the root (keep it if it already exists) for non-intent reference materials.
6. Check whether the project is already inside a Git repository (including nested cases where a parent directory is a Git repository); if not, initialize a Git repository.
7. Check whether MukiDoc is complete. Include notes in the output for any newly created `information/` directory and Git repository, mentioning that they can be deleted if not needed.
