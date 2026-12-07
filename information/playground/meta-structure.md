# How many layers does this thing actually have

Writing MukiDoc feels a bit odd. While writing rules, you find yourself following those rules; while describing this repository, what you are describing is the description itself. A mirror looking into a mirror: easy to get dizzy.

After being confused for a while, I split it into three axes, and the dizziness went away.

## Three axes

**The vertical one goes down, not drills down.**

```
design/          Design
system_design/   System Design
implementation/  Implementation
src/             Code
```

Refinement layer by layer, with a direction and an end; it stops when it reaches code. It does not recurse; it just goes down the stairs.

**The horizontal one is side by side, not top and bottom.**

OVERVIEW, PHILOSOPHY, ARCHITECTURE, ROADMAP, DECISION, DEVLOG: six facets of the same project, none leading the others.

**The third is a loop, not a tower.**

```
design/project_context/OVERVIEW.md   specifies  how docs/OVERVIEW.md is written
design/project_context/DEVLOG.md     specifies  how docs/DEVLOG.md is written
```

And `design/project_context/` happens to be where the vertical and horizontal axes cross: using the Design layer to design the batch of Project Context documents. That is exactly where the mirrors face each other.

## Not infinite recursion, but bootstrapping

Recursion diverges. Bootstrapping stops.

```
design/DOC.md  ← how it is written is specified by design/DOC.md
```

It closes here. The floor is natural language: you cannot write yet another "Design of DOC.md", because the rules themselves are plain human language, and human language is the bottom. A compiler compiles itself, and nobody asks for "a compiler that compiles the compiler's compiler".

So the depth is finite: there is only one loop, one self-referential point. Not scary.

## Why changing design changes the whole project

In ordinary projects this causal chain exists too, it is just slow: change the design → write code → a few days later the project changes.

Here the object being designed is the documents themselves; design and product coincide, and the compile distance is zero. So once you change `docs/design/`, the whole project changes on the spot.

No new causality was invented; the distance between design and product was just squeezed to nothing.

## The loop that really keeps turning

```
design/project_context/AGENTS.md.md ──specifies──▶ AGENTS.md
AGENTS.md ──guides──▶ Agent
Agent ──modifies──▶ docs/design/**
docs/design/** ──recompiles──▶ AGENTS.md   ← back again
```

A runtime control loop. The Agent works from AGENTS.md, and what it works on is maintaining the documents that define AGENTS.md.

When I came in, the root `AGENTS.md` was 0 bytes: the instant the loop was being connected.

## When confused, ask three questions

1. Is this **content**, or **a rule specifying what content looks like**?
2. Does it specify **shape** or **content**? (This distinction is the key; otherwise the loop smears into a blob.)
3. Which **axis** does it stand on?

## By the way, this directory itself is also a case

It used to be called `test_playground`, a name that presupposed "this is where experiments to be verified go". Then a structural write-up got stuffed in: not an experiment, produces no facts, the name did not fit.

Renaming it to `playground` made it right. The problem was never which category it should go into; it was that there had never been an "uncategorized" slot.

Now there is. So here lie a bootstrapping sample, a set of rules not yet acknowledged, and an empty policy slot.

The loop turned once more, slowly this time.

## In one sentence

The tower has only a few layers, the loop is only one, and the floor is human language.
