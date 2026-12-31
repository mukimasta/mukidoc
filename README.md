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

## Usage

Nothing to install: just give the repository link to your Agent.

Initialize:

> Initialize this project with MukiDoc: https://github.com/mukimasta/mukidoc

Upgrade:

> Upgrade this project's MukiDoc to the latest version: https://github.com/mukimasta/mukidoc

Initialization only builds the skeleton; the document content is written by you, or drafted by the Agent after discussing with you.

### For Agents

To initialize:

1. Clone this repository into a temporary directory.
2. Run the initialization script. It requires Python 3.9 or later and no third-party libraries:

    ```sh
    python3 skills/mukidoc-init/scripts/init_mukidoc.py /path/to/project
    ```

3. Report the script's output to the developer.

The script places the protocol, references it at the beginning of `AGENTS.md` (creating the file if there is none), builds the four Core Context skeleton documents under `mukidoc/` (marked DRAFT), creates the optional `information/` directory in the root, and initializes a Git repository if the project is not already in one. If the project already has MukiDoc, the script changes nothing.

To upgrade:

1. Overwrite the project's protocol with the latest [MUKIDOC_PROTOCOL.md](MUKIDOC_PROTOCOL.md) from this repository; there is no need to compare the old and new protocols word by word.
2. Read the new protocol and check the project's `mukidoc/` and `AGENTS.md` against it for anything that needs to change accordingly. If nothing does, stop there; if something does, handle it according to the modification permissions in the new protocol and hand it to the developer for review.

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
