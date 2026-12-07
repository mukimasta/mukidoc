---
trust: DRAFT
---
# MUKIDOC_PROTOCOL.md DESIGN


`MUKIDOC_PROTOCOL.md` tells the Agent how to work in a MukiDoc project: how to understand the documents in `mukidoc/`, how to refer to them according to trust level, how to develop based on the developer's intent, and how to maintain the documents. The Agent reaches the protocol from the project entry `AGENTS.md`.

A project using MukiDoc gets only the protocol and cannot see MukiDoc's own documents. The protocol must be self-contained: the rules are written in full, and it does not reference documents in the MukiDoc source repository.

The protocol states MukiDoc's version number at the top, and its body has four parts:

**Role → MukiDoc → Documents → Development**

1. Role: the relationship between the developer and the Agent. Intent belongs to the developer, implementation belongs to the Agent. Within the scope where intent is clear, the Agent moves forward on its own and decides the implementation approach, debugging and task breakdown; when intent is unclear or needs to change, it hands back to the developer.
2. MukiDoc: why MukiDoc exists, the map of `mukidoc/`, and the trust level markers, so the Agent knows how to treat content of different trust levels. The protocol gives the map, the boundaries and the constraints that must not be broken; it does not prescribe a reading order or a fixed process, and the Agent decides how much context to read based on the current task.
3. Documents: what Core Context and Node Context each record, the directory structure, the general content specs, and how the Agent marks trust levels when writing documents.
4. Development: implementation follows intent, refactor proactively to fit intent, and when documents are missing or wrong, propose to the developer.

After MukiCheck is in place, an Evaluate part will be added.

## Compilation

The protocol is compiled from MukiDoc's own VERIFIED and DRAFT documents; it is the Agent-facing version of those documents. It keeps content that affects the Agent's understanding, judgment and behavior, and leaves out derivations and elaborations meant for people. To change the protocol, change the source documents first and then recompile; do not edit the protocol directly.

When compiling, keep the source documents' original wording as far as possible, only cutting and adding necessary transitions, and minimizing rewording.
