# MukiDoc

MukiDoc is a documentation architecture method for software projects.

What it is concerned with is not "which standard documents should be written", nor "how to do software development", but:

> How the knowledge in a software project should be organized by abstraction level and responsibility, so that people can continuously express design intent through documents, and implementers—especially AI Agents—can carry out actual development based on these documents.

MukiDoc's core starting point is to raise documents from "explanatory material after the code is done" to the primary carrier of knowledge in a project.

In traditional development, people usually work directly on code, and documents mostly serve to explain and supplement.

In AI-assisted / agentic development, another way of working is possible:

> People mainly maintain intent, design, constraints, and judgment;  
> Agents are mainly responsible for translating these step by step into concrete implementation and code.

In this mode, documents are no longer just documentation, but become the main interface between people and implementation.

---

## Core idea

MukiDoc emphasizes a knowledge structure refined layer by layer.

A project usually starts from very high-level intent, then keeps converging toward concrete implementation:

```text
Intent
  ↓
Design
  ↓
System Design
  ↓
Implementation Design
  ↓
Code
```

There is no absolute boundary between "design" and "implementation" among these layers.

More precisely:

> A lower-level Design is often the Implementation of a higher-level Design.

For example, in a bookstore system:

- "Users can search for, buy, and manage books" is higher-level design;
- "The system consists of modules such as Catalog, Order, Inventory, and Account, which collaborate according to some flow" is System Design;
- "Use a certain database, framework, protocol, and code structure to realize these modules" is Implementation Design;
- The final code is the concrete realization of these designs.

Therefore, MukiDoc does not try to find an absolute Design / Implementation boundary.

What it cares about more is:

> At which abstraction level is this piece of knowledge?

---

## Four main knowledge areas

MukiDoc's core document structure is built around four areas:

```text
design/
system_design/
implementation/
evaluation/
```

### Design

Design describes:

> What the thing being built should itself be like.

It focuses on features, rules, behavior, domain logic, interaction, experience, and so on.

This layer should be as independent of specific technical implementation as possible.

If the underlying technology is replaced and this knowledge should still hold, it usually belongs to Design.

---

### System Design

System Design describes:

> How the software system should be organized and run internally in order to implement the Design.

Here internal modules, data models, state, lifecycles, runtime flows, and collaboration between modules start to appear.

It has already entered the internal structure of the software, but still should not bind too early to specific frameworks, databases, protocols, or code forms.

It is an important intermediate layer between domain design and engineering implementation.

---

### Implementation

Implementation in MukiDoc is more accurately Implementation Design.

It describes:

> Which concrete technical and engineering approach the current version of the software chooses to implement the System Design.

Here concrete tech stacks, frameworks, protocols, code structure, data structures, storage approaches, serialization formats, and other engineering details can appear.

It is still a kind of design; it is just that the object of design has become the concrete implementation.

The real final implementation lives in the code.

---

### Evaluation

Evaluation is not just testing.

It answers:

> On what grounds do we believe the preceding design and implementation are correct, effective, or good enough?

Evaluation can target any of the layers: Design, System Design, and Implementation.

Different projects may evaluate in completely different ways, so MukiDoc does not force Evaluation to use a unified classification.

It may focus on correctness, performance, system behavior, model effectiveness, usability, experience, or other questions the project itself cares about.

The results of Evaluation should be able to drive design changes in return, so the whole process is not one-way:

```text
Design
   ↓
System Design
   ↓
Implementation
   ↓
Code
   ↓
Evaluation
   └────────→ feedback → Design
```

---

## Project-level knowledge and local knowledge

Besides the four main areas above, MukiDoc also distinguishes project-level knowledge from local knowledge.

Some information does not naturally belong to any specific module, but is something the whole project needs to understand.

For example:

- what the project is from the outside;
- the project's long-term ideas and principles;
- which parts the system as a whole consists of;
- what stage the project has currently reached;
- which key changes happened during development;
- which decisions are worth remembering long-term.

These are suited to exist as project-level documents.

Their role is not to replace specific Design or Implementation documents, but to provide a global cognitive framework for the whole project.

An important principle of MukiDoc is:

> Documents should live where the knowledge most naturally belongs, rather than being forcibly classified to fit a template.

Therefore, directories are a cognitive organizing tool, not a strict ontological classification.

---

## Information and experimental knowledge

MukiDoc also allows an auxiliary information area.

It can hold:

- feasibility research;
- investigations of tool and dependency capabilities;
- external materials;
- algorithm or technical notes;
- knowledge that has not yet entered formal design.

Within it there can be a `test_playground/`, dedicated to exploratory experiments.

It can hold:

- benchmarks;
- feasibility tests;
- algorithm correctness experiments;
- performance experiments;
- library / API capability tests;
- temporary verification.

The difference between this and Evaluation is:

> `test_playground/` is for exploring and discovering;  
> `evaluation/` is for forming relatively formal judgments and conclusions.

---

## The role of Architecture

MukiDoc holds that a project needs a global Architecture view.

Architecture is not simply a collection of Design, System Design, and Implementation.

Its role is:

> To provide a stable map of the system before going into local details.

Architecture should help readers understand:

- what the main components of the system are;
- what each part is responsible for;
- where the boundaries are;
- what relationships exist between them.

It is the project-level navigation structure, and important context before a person or Agent goes deeper into specific documents.

---

## Decisions and development history

MukiDoc does not require a complex ADR system.

Design decisions should live as naturally as possible in the corresponding documents:

```text
Background
→ Constraints
→ Problem
→ Reasoning
→ Design
→ Impact
```

Readers should be able to understand why a solution was reached by reading the design itself.

For key decisions that are worth remembering separately long-term but do not need a full document, a concise decision supplement document can be used.

Its role is only supplementary, not to become the sole place where all design reasoning is stored.

In addition, MukiDoc values the project's development and evolution history.

A development record maintained in chronological order can hold:

- what was done in a certain stage;
- what was discovered;
- what was solved;
- why important adjustments happened.

This is different from Git history.

Git history records code changes, while this holds the development history at the level of project understanding.

---

## MukiDoc and AI Agents

MukiDoc is not a system that can only serve AI development.

But it is very well suited to Agent-driven software development.

The reason is:

> The project's key knowledge does not depend on a particular chat, a particular developer's brain, or a particular Agent's temporary context, but is explicitly kept in the project's own documents.

Therefore, when a new Agent takes over a project, it can rebuild its understanding of the project by reading the documents.

Ideally:

```text
Human Intent
    ↓
Documentation
    ↓
Agent
    ↓
Code
```

When the implementation result does not match the intent, people should first modify the design or constraints in the documents, rather than making lots of local patches directly in the code.

This reduces the long-term drift of:

```text
The documents say A
The code implements B
The person's real intent is C
```

From this angle, MukiDoc can treat documents as:

> the control surface of human–agent collaboration.

---

## Do not create documents for the sake of completeness

MukiDoc is not checklist-driven documentation.

A project does not need to create every possible document in order to "conform to MukiDoc".

If a project has no complex data model, there is no need for a dedicated data model document.

If there is no API, an empty API document should not be created just to make the directory look nice.

If a piece of knowledge is simple enough, it can live directly in the corresponding module document.

The core principle is:

> Structure should serve knowledge, not the other way around.

What MukiDoc provides is a documentation architecture and abstraction levels, not a requirement that a project fill in a template.

---

# The MukiDoc repository itself

MukiDoc's open-source repository should be a Meta project.

That is:

> This repository not only explains MukiDoc; it also uses MukiDoc to describe MukiDoc.

Therefore, the repository itself is a real instance of this system.

One structural convention to note:

```text
README.md
docs/
```

The root `README.md` is the GitHub / repository entry page.

It does not belong to the MukiDoc documentation system itself; it is only responsible for:

- explaining in very few words what this repository is;
- guiding readers into `docs/`;
- saying where to start reading.

Everything that truly belongs to the MukiDoc method lives entirely inside:

```text
docs/
```

In other words, this repository forms a recursive structure of its own:

> MukiDoc uses MukiDoc to describe and organize MukiDoc.

This is not an extra example project, but the design of the project itself.

---

## Ultimate goal

What MukiDoc hopes to form is not a heavy set of software engineering standards, but a lightweight, clear, evolvable documentation architecture for software projects.

It should help people keep answering:

> What are we doing?  
> Why is it designed this way?  
> How should the system work internally?  
> How is it currently implemented, concretely?  
> How do we know it is right?  
> How did the project get to where it is today?

And let these answers live in the project itself long-term, rather than being scattered across people's heads, chat logs, or code details.

MukiDoc's core value can be summarized as:

> **Organize a software project's intent, design, implementation knowledge, and evaluation basis by abstraction level, so that documents become the project's long-term, inheritable knowledge structure.**

In Agent-driven development, this further means:

> **People maintain project knowledge; Agents implement project knowledge.**
