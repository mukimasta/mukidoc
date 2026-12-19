# MukiDoc

> 中文原版 / Chinese original: [mukidoc-zh](https://github.com/mukimasta/mukidoc-zh)

MukiDoc is a set of document specs. It hopes that in the Agent-Native era, people can still achieve systematic control over a project, and can do so more precisely and efficiently.

## Why

A prompt is a compression of the developer's real intent. For the parts a prompt does not cover, AI picks an approach of its own; once settled, the approach becomes an established fact, and all later development follows it as a spec. AI cannot tell which parts are the developer's firm intent and which are merely temporary or even wrong implementations. As sessions come and go, the documents and code AI produces drift further and further from the developer's real intent.

MukiDoc records only the developer's intent, so that the implementation follows the intent, not the other way round. The developer only needs to read, review and edit a small, trustworthy set of documents to keep designing and driving the whole project.

## Document Structure

```
project/
├── AGENTS.md              project entry, references the protocol at the top
├── MUKIDOC_PROTOCOL.md    protocol: tells the Agent how to work in a MukiDoc project
├── (information/)         optional: non-intent reference materials such as research and raw materials
└── mukidoc/
    ├── OVERVIEW.md        project overview
    ├── PHILOSOPHY.md      project philosophy
    ├── ARCHITECTURE.md    project architecture
    ├── ROADMAP.md         project roadmap
    ├── (TOP_DESIGN.md)
    ├── (TOP_IMPLEMENTATION.md)
    ├── (TOP_EVALUATION.md)
    └── _nestable_node_/
        ├── (DESIGN.md)
        ├── (IMPLEMENTATION.md)
        └── (EVALUATION.md)

(): optional
```

The first four are Core Context, about the project as a whole; the rest are Node Context, recording design, implementation and evaluation decisions about specific parts of the project, created as needed.

A trust level can be marked on a whole document, a heading, or a piece of inline text:

1. VERIFIED: written or fully reviewed by the developer; the Agent follows it as firm intent and may not change it on its own.
2. DRAFT: the developer's draft, or content written by the Agent with the developer's vague agreement; referred to as a provisional spec.
3. UNKNOWN: content the developer has not looked at; the Agent judges its trustworthiness itself.

## Initialization

Requires Python 3.9 or later, no third-party libraries:

```sh
python3 skills/mukidoc-init/scripts/init_mukidoc.py /path/to/project
```

The script places the protocol, references it at the beginning of `AGENTS.md` (creating the file if there is none), builds the four Core Context skeleton documents under `mukidoc/` (marked DRAFT), creates the optional `information/` directory in the root, and initializes a Git repository if the project is not already in one. If the project already has MukiDoc, the script changes nothing.

You can also hand the whole `skills/mukidoc-init/` directory to an Agent that supports Skills and have it initialize according to [SKILL.md](skills/mukidoc-init/SKILL.md); the result is exactly the same as running the script directly.

Initialization only builds the skeleton; the document content is written by you, or proposed by the Agent after discussing with you.

## Learn More

1. [Overview](mukidoc/OVERVIEW.md), [Philosophy](mukidoc/PHILOSOPHY.md), [Architecture](mukidoc/ARCHITECTURE.md), [Roadmap](mukidoc/ROADMAP.md)
2. [The full protocol](MUKIDOC_PROTOCOL.md)

## Development

This repository is the English translation of MukiDoc; the Chinese repository [mukidoc-zh](https://github.com/mukimasta/mukidoc-zh) is the only source, and this repository is synced as a whole by translation after each Chinese release.

After changing the protocol, sync it into the initialization Skill and run the tests:

```sh
python3 scripts/sync_skill_assets.py
python3 -m unittest discover tests
```
