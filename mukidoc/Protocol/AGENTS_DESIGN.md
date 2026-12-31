---
trust: VERIFIED
---
# AGENTS.md DESIGN

`AGENTS.md` is the project description for Agents to read. At its beginning, insert the statement that the project uses MukiDoc and reference the protocol. This way the protocol is replaced as a whole with each MukiDoc version, and updating it does not affect the project's own `AGENTS.md`.

The beginning of the protocol states the version and the link to the MukiDoc repository. The protocol is copied into each project; from this, the people and Agents reading it can find where it comes from, and know where to get the new version when upgrading. The protocol only says to look up the steps in the repository's README when upgrading, and does not include the steps themselves: upgrades are rare, and with the steps kept in the repository, every project always sees the latest ones.

Reference the protocol by path only, without `@` import. Because MukiDoc projects can be nested, `@` import would load multiple layers of MukiDoc protocol repeatedly.

Template:

```markdown
# AGENTS

This project uses MukiDoc: the developer's intent is recorded in `mukidoc/`; read the protocol `MUKIDOC_PROTOCOL.md` first. If you have already read the same protocol, do not read it again.

_The project's own AGENTS.md content_

```
