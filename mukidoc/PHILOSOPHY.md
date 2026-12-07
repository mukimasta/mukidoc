---
trust: VERIFIED
---

# Philosophy


## Situation and Problem

In the AI-Native era, AI's ability to produce project prototypes has grown enormously, and its ability to iterate on existing projects is also very strong. But people's overall control over their projects keeps declining. The core reasons are as follows:

When we work on a project, we give prompts. But a prompt is a compression of the intent behind what we really want, whether the compression comes from laziness or omission in how we phrase things, or from our intent simply being impossible to cover clearly in a prompt. So a prompt does not determine the product. For the parts the prompt does not cover, AI picks whatever approach it considers suitable, and so a gap opens between the result and our intent.

Once AI settles on an approach, it becomes an established fact that affects all later interaction and development with AI. AI cannot tell whether an established fact in the repository is a firm intent decision the developer made about the project, a temporary, changeable implementation the developer made to get a feature working, or merely an arbitrary or even wrong implementation. AI follows all of them as existing specs. As time passes and new sessions start, AI writes its inaccurate understanding of the prompts into documents, producing drift, while the old prompts fade out of context, and this gets worse.

This is interference, or "drift", or "pollution". The fact is: **in the AI-Native era, the documents and code AI produces are not aligned with the developer's real intent.**

For example: when the developer implements a login system, AI chooses on its own to use email as the user's unique identifier. The developer's real intent may be to add more methods in the future, without having raised the idea of extension yet. Yet through implementation and drift, AI turns "email as the identifier" into a firm project decision. Later development carries this implicit decision forward and it affects the project's development, possibly tying all state to email. In the MVP stage the impact is limited, but once the project expands, clearly unreasonable decisions get rationalized by the established facts in code or documents, hindering healthy development and refactoring.

![](attachments/Pasted%20image%2020261205162132.png)


In AI-Native development, some ideas in existing software development frameworks amplify these problems.

First, the documentation system: what should documents record? In the past, documents not only recorded project decisions but were also a compression of the project's implementation, letting developers understand the project quickly. Code and documents at different levels were maintained by developers with different degrees of control over and understanding of the project, so they were all aligned with intent. But in today's AI-Native world, documents have become accomplices of misalignment. AI actively changes documents, making them ever larger, until they grow beyond what the developer is able to review, yet AI follows documents by default, and this leads to drift. For example, Claude Code's `/init` mechanism generates `CLAUDE.md` from the codebase, including conventions that guide later development, and pollution easily arises there. AI can now read and understand an entire codebase, so we need to rethink what documents are for.

Then the testing system: tests generated from misaligned code can only constrain the correctness of a module; they should not become a constraint on the correctness of the whole system. AI can ensure the correctness of existing code, but the constraints on the project as a whole need to be defined by the developer personally.

Finally, incremental development: in development practice, we respect established facts by default and minimize refactoring, which is also where spaghetti code comes from. But in the AI-Native era, Code is Cheap, and refactoring early costs far less than the rigidity that following creates. Respecting established facts too much deepens and hardens the drift and misalignment described above, making them ever more entrenched. Since drift is unavoidable, we should strengthen the position of the person's real intent all the more, and keep micro-refactoring from the architecture level onward to fit the developer's dynamic real intent.

![](attachments/Pasted%20image%2020261205160913.png)

## Core Approach

Above we discussed these situations:
1. The gap between real intent and the prompt, that is, the inaccuracy and insufficiency of prompts
2. AI filling in intent by imagination during implementation, which leads to misalignment
3. Inaccurate intent being inherited as specs to be followed

The first and second cannot be avoided. In AI-Native software engineering, we should not try to eliminate this drift and misalignment, but manage it as an unstable system we have to face.

MukiDoc hopes the process of intent is preserved by people as completely as possible. Prompts feel short and colloquial: "generate ... in one sentence". So MukiDoc hopes to record intent in structured documents and keep it persistently, not only in the prompt context.

**MukiDoc hopes to make intent documents the core of software engineering and the highest reference for the Agent.**

We cannot write down all the real intent, but we can adjust the Agent's degree of confidence in different content.

So MukiDoc records only the project developer's intent. The key is the direction of dependency: the project's implementation follows the developer's intent, not the other way round. AI may not change MukiDoc at will. This separates serious core decisions from insignificant, changeable ones, and keeps the existing implementation from being mistaken for intent.

We need to give the Agent context about what we need to do, and also tell the Agent why we are doing it. This way the Agent understands the project more deeply and produces less drift.

When using MukiDoc, documents are expected to be written by people personally, especially the high-level philosophy documents. Only then does a positive feedback loop form. The Agent can always rely on this small, trustworthy "spine" of documents to keep the system's iteration from straying from its center.

In this way, the developer's control over the project can be greatly improved through MukiDoc.
