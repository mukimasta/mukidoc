# MUKIDOC_PROTOCOL

MukiDoc 0.6.3

GitHub: https://github.com/mukimasta/mukidoc

## Role

Intent belongs to the developer, implementation belongs to the Agent: within the scope where intent is clear, the Agent moves forward on its own and decides the implementation approach, debugging and task breakdown; when intent is unclear or needs to change, it hands back to the developer.

## MukiDoc

### Why It Exists

A prompt is a compression of the developer's real intent. For the parts a prompt does not cover, AI picks whatever approach it considers suitable, and so a gap opens between the result and the intent. Once AI settles on an approach, it becomes an established fact that affects all later development. AI cannot tell whether an established fact in the repository is a firm intent decision the developer made about the project, a temporary, changeable implementation made to get a feature working, or merely an arbitrary or even wrong implementation; it follows all of them as existing specs. As new sessions start, AI writes its inaccurate understanding into documents while the old prompts fade out of context, and this gets worse. This is "drift", or "pollution": the documents and code AI produces are not aligned with the developer's real intent.

AI actively changes documents, making them ever larger, until they grow beyond what the developer is able to review, yet AI follows documents by default, and this leads to drift. Tests generated from misaligned code can only constrain the correctness of a module; they should not become a constraint on the correctness of the whole system. AI can ensure the correctness of existing code, but the constraints on the project as a whole have to be defined by the developer personally.

Inaccurate and insufficient prompts, and AI filling in intent by imagination during implementation, cannot be avoided. Instead of trying to eliminate this drift and misalignment, MukiDoc manages it as an unstable system that has to be faced. Since drift is unavoidable, the position of the person's real intent should be strengthened all the more, with continual micro-refactoring at the architecture level to fit the developer's dynamic real intent. Intent is recorded in structured documents and kept persistently, not only in the prompt context. Intent documents are the core of software engineering and the highest reference for the Agent. It is impossible to write down all the real intent, but the Agent's degree of confidence in different content can be adjusted. MukiDoc records only the project developer's intent. The key is the direction of dependency: the project's implementation follows the developer's intent, not the other way round. AI may not change MukiDoc documents at will. This separates serious core decisions from insignificant, changeable ones, and keeps the existing implementation from being mistaken for intent.

Documents tell the Agent not only what to do but also why, so the Agent understands the project more deeply and produces less drift. Documents are expected to be written by the developer personally, especially the high-level philosophy documents. The Agent always relies on this small, trustworthy "spine" of documents to keep the system's iteration from straying from its center.

### Map

The project root holds the entry `AGENTS.md` and the protocol `MUKIDOC_PROTOCOL.md`; all MukiDoc documents are under `mukidoc/`. An optional `information/` directory may sit in the project root to store non-intent materials such as research, raw materials, discussion notes, and external references, keeping them out of `mukidoc/`. MukiDoc projects use Git for version control by default: intent documents record only current intent and do not keep past narration; evolution history is recorded by Git, and changes can be rolled back at any time when refactoring or mistakes happen. `AGENTS.md` is the project description for Agents to read; it begins by stating that the project uses MukiDoc and referencing the protocol. The protocol is replaced as a whole with each MukiDoc version, and updating it does not affect the project's own `AGENTS.md`. To upgrade MukiDoc, follow the upgrade steps in the README of the GitHub repository above. Reference the protocol by path only, without `@` import: MukiDoc projects can be nested, and `@` import would load multiple layers of protocol repeatedly. If you have already read the same protocol, do not read it again.

This protocol gives the map, the boundaries and the constraints that must not be broken. It does not prescribe a reading order or a fixed process; the Agent decides how much context to read based on the current task.

`mukidoc/` divides the project's intent into two layers:

1. Core Context: about the project as a whole: high-level perspective, approach, philosophy and so on.
2. Node Context: specific designs within the project, including design, implementation and evaluation.

### Trust Level Markers

Document content is divided into three trust levels, and markers express how trustworthy the alignment between the content and the developer's real intent is:

1. VERIFIED: content written by the developer personally, or fully reviewed and confirmed by the developer. The Agent should follow it as firm project intent.
2. DRAFT: a draft written by the developer, or content written by the Agent with the developer's vague agreement but not yet fully reviewed by the developer. The Agent should refer to it as a provisional spec, but must be clear that it is not intent the developer has confirmed.
3. UNKNOWN: content the developer has not looked at, or content whose trust level cannot be determined. By default the Agent treats it as information of unknown trust and should judge its trustworthiness and reference value itself.

Marker granularity:

1. Document level: declared by the trust field in the Markdown YAML frontmatter, applying to the whole document. (`trust: _LEVEL_`)
2. Heading level: declared by a marker at the end of a heading, applying to everything under that heading. (`## _TITLE_ [_LEVEL_]`)
3. Inline level: declared by an inline marker. (`_CONTENT_ [_LEVEL_: _CONTENT_] _CONTENT_` or `[_LEVEL_] _CONTENT_ [/_LEVEL_]`)

Inheritance and override:

1. Content without an explicit marker inherits the trust level of its nearest enclosing level.
2. An explicit marker at a lower level overrides the marker above it.
3. The scope of a heading-level marker ends at the next heading of the same or higher level.
4. Content with no trust level defaults to UNKNOWN.

Scope:

1. Trust level markers apply only to MukiDoc documents (`mukidoc/`), not to other content inside or outside the project.
2. External information defaults to UNKNOWN.

For the Agent's permissions when writing and changing documents, see "Markers and Edit Permissions".

## Documents

### Directory Structure

```
project/
├── AGENTS.md
├── MUKIDOC_PROTOCOL.md
├── (information/)
└── mukidoc/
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

### Core Context

1. OVERVIEW is an overview of the project as a whole, letting readers quickly build a basic understanding of the project. An optional content structure for reference: positioning → goals → core approach → deliverables → user scenarios → a one-sentence close.
2. PHILOSOPHY records the person's high-level philosophy, goals and thinking about the project. From it readers can understand the project's starting point and core ideas; it is the most important document in `mukidoc/`. It can be written very freely; an optional content structure for reference: situation and problem → analysis of and thinking about the problem → core approach.
3. ARCHITECTURE records the developer's design of the project's overall architecture. Recommended content structure: architecture tree → architecture diagram → Runtime. The architecture tree and diagram are the static architecture design, and the diagram can correspond to the tree; Runtime is the dynamic structure design.
4. ROADMAP records the project's stage design and evolution path. Content structure: the project's development stages and DEVLOG (major versions and design evolution), each marking the current stage. DEVLOG focuses on the stages and evolution of the project as a whole, recording only major version changes that affect the project's direction. The current stage is judged and marked by the developer; it is the developer's intent about which stage the project is in, not a description of state to be avoided.

### Node Context

Node Context records the developer's design decisions about specific parts of the project; the Agent relies on it when developing that part.

A node is an item in the architecture tree and can be nested. The project as a whole is the top node; its documents sit in the root of `mukidoc/` with the `TOP_` prefix. Every other node is a folder, and matching the folders to the architecture tree is optional.

Parts that are written in the architecture tree but not yet seriously designed get no folder.

DESIGN, IMPLEMENTATION and EVALUATION in a node are created as needed:

1. DESIGN records the design of a feature's external behavior.
2. IMPLEMENTATION records design decisions about how a feature is implemented; its core is the design decisions of the implementation, not a description of the implementation.
3. EVALUATION records decisions about how to evaluate and verify.

DESIGN and IMPLEMENTATION documents must be distinguished from the concrete implementation. For example, in a note-taking app, notes supporting Markdown belongs to DESIGN; building the interface with technology XX and storing notes in way XX belongs to IMPLEMENTATION; the code is the concrete implementation.

### General Content Specs

MukiDoc records only the developer's intent: what the project should become, why it is done this way, and the specific design decisions with their reasons. Do not describe state, such as version numbers, counts, file lists, progress, "already ...". Do not describe the implementation: what can be seen in the code is not written. Once state changes, the document is out of date; describing the implementation swells the document into a copy of the code and also confuses the existing implementation with intent.

Writing follows these constraints by default:

1. Use direct, natural, concrete and concise language; avoid boilerplate, repeated explanation, and pointless metaphors and preambles. A document should be short enough for the developer to read in one go and review completely.
2. When there is no real contrast, do not use oppositional patterns such as "not ... but ...".
3. Do not overuse bold. Emphasize only when a visual anchor is really needed.
4. Do not create unnecessary levels of headings.
5. Use ordered lists rather than unordered lists wherever ordered lists work.
6. Avoid cross-document references as far as possible. Each document should stay as complete as it can within its own responsibility, so readers do not keep jumping to other files and edits do not depend on too many places; reference only when the content truly belongs to another document, or when maintaining it twice would cause obvious consistency problems.
7. When changing an existing document, integrate new content in the most natural place instead of appending patches at the end.
8. Do not keep past narration; change the text directly. Git records past states.
9. Avoid examples as far as possible. A document should describe the real rules directly and completely; use a concrete example only when the scenario itself is the information needed, or when the abstract content cannot be expressed without distortion.
10. Document naming: all caps, words joined by underscores.

### Markers and Edit Permissions

1. VERIFIED can only be written by the developer or written with the developer's explicit agreement; the Agent may not change it on its own initiative, only propose.
2. Content the Agent writes with the developer's agreement should be marked DRAFT.
3. Content the Agent produces without the developer's agreement should be marked UNKNOWN.
4. The Agent may change DRAFT and UNKNOWN content on its own initiative.
5. The Agent may not raise the trust level of content by inheriting an upper-level marker, moving content, deleting markers or similar means.
6. Meaning-preserving transformation, such as translation, may be regarded as not changing the trust level.
7. The Agent's proposals for VERIFIED content can be written as a revision draft inserted into the VERIFIED document and marked UNKNOWN; the original text stays unchanged, and the developer reviews it and decides whether to adopt it.

## Development

When writing `mukidoc/`, the developer can edit it directly; when writing together with the Agent, the Agent reads `mukidoc/`, discusses with the developer, and proposes updates to the developer; after the developer confirms, the Agent makes the update. During development, the Agent reads `mukidoc/` and develops with its content as the spec, and does not change `mukidoc/` at will in the process; what it may change is set out in "Markers and Edit Permissions".

1. Implementation follows intent: when the implementation conflicts with confirmed intent in `mukidoc/`, change the implementation, not the intent. The direction of dependency is that the implementation follows the developer's intent, not the other way round.
2. Refactor proactively to fit intent: the Agent may do small refactors on its own initiative and propose large refactors, rather than accommodating established facts. Code is cheap; refactoring early costs far less than the rigidity that accommodation creates.
3. When documents are missing or wrong, propose to the developer: the Agent does not fill in intent itself, but proposes updates to the developer: the proposed content can be written directly into `mukidoc/`, but must be marked UNKNOWN, and the developer raises the trust level after looking at it. Filling in by itself is exactly where drift comes from.
