---
trust: VERIFIED
---

# Overview

MukiDoc is a set of document specs.

MukiDoc hopes that in the Agent-Native era, people can still achieve systematic control over a project, and can do so more precisely and efficiently.

In the AI-Native era, the documents and code AI produces drift away from the developer's real intent. MukiDoc provides structured documents covering high-level design philosophy and design intent for features at every level, and through tools such as trust level markers, it aims to make intent the core of software engineering and the highest reference for the Agent.

A MukiDoc document structure looks like this:

```
mukidoc/
├── OVERVIEW.md
├── PHILOSOPHY.md
├── ARCHITECTURE.md
├── ROADMAP.md
├── (TOP_DESIGN.md)
├── (TOP_IMPLEMENTATION.md)
├── (TOP_EVALUATION.md)
└── _nestable_node_/
    ├── (DESIGN.md)
    ├── (IMPLEMENTATION.md)
    └── (EVALUATION.md)

(): optional
```

**Deliverables.**

1. A template for the project entry `AGENTS.md` and a protocol `MUKIDOC_PROTOCOL.md`, telling the Agent how to work in a MukiDoc project.
2. A Skill and a script for initializing MukiDoc, which build a minimal skeleton for a project.
3. MukiCheck: an evaluation tool that checks whether MukiDoc documents are healthy.

**User scenario.** You can imagine the project's design together with the Agent, settle your gradually clarifying intent into MukiDoc's four top-level documents and the documents of each module, and then hand the implementation to the Agent. You only need to read, review and edit a small, trustworthy set of documents to keep designing and driving the whole project. You can switch sessions or change Agents at any time, and you can boldly adjust the design and let the Agent refactor the implementation proactively. As the project keeps growing, what you accumulate is not just more and more code but an ever clearer project intent. Even when the project becomes very large, you still keep a firm grip on the whole system and its direction.
