---
trust: VERIFIED
---
# Document Specs DESIGN

MukiDoc divides the project's intent into two layers:
1. Core Context: about the project as a whole: high-level perspective, approach, philosophy and so on
2. Node Context: specific designs within the project, including design, implementation and evaluation

In Core Context, MukiDoc designs four documents:
3. OVERVIEW gives a basic overview of the project
4. PHILOSOPHY tells the project's ideas, philosophy, reasons, and thinking
5. ARCHITECTURE describes the project architecture from the perspective of the whole system
6. ROADMAP tells the project's overall course and direction

Node Context lands on concrete overall designs or module designs:
1. DESIGN records the design of a feature's external behavior
2. IMPLEMENTATION records design decisions about how a feature is implemented; its core is the design decisions of the implementation, not a description of the implementation
3. EVALUATION records decisions about how to evaluate and verify


## Directory Structure

The project root holds the entry `AGENTS.md` and the protocol `MUKIDOC_PROTOCOL.md`; all MukiDoc documents are under `mukidoc/`. An optional `information/` directory may sit in the project root to store non-intent materials such as research, raw materials, discussion notes, and external references, keeping them out of `mukidoc/`.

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

