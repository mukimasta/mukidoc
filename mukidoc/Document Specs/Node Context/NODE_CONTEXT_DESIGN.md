---
trust: VERIFIED
---
# Node Context Design

Node Context records the developer's design decisions about specific parts of the project; the Agent relies on it when developing that part.

## Nodes

A node is an item in the architecture tree and can be nested. The project as a whole is the top node; its documents sit in the root of `mukidoc/` with the `TOP_` prefix. Every other node is a folder, and matching the folders to the architecture tree is optional.

Parts that are written in the architecture tree but not yet seriously designed get no folder.

DESIGN, IMPLEMENTATION and EVALUATION in a node are created as needed.

## DESIGN Design

DESIGN records the design of a feature's external behavior.

## IMPLEMENTATION Design

IMPLEMENTATION records design decisions about how a feature is implemented; its core is the design decisions of the implementation, not a description of the implementation.

## EVALUATION Design

EVALUATION records decisions about how to evaluate and verify.



DESIGN and IMPLEMENTATION documents must be distinguished from the concrete implementation. For example, in a note-taking app, notes supporting Markdown belongs to DESIGN; building the interface with technology XX and storing notes in way XX belongs to IMPLEMENTATION; the code is the concrete implementation.
