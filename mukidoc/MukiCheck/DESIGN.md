---
trust: UNKNOWN
---
# Checks

How to know whether the decisions made really hold, and whether the documents themselves are healthy.

## EVALUATION for Each Node

When a node's decisions need to be verified, write `EVALUATION.md` in the node; one spanning several nodes goes in their nearest common parent, and one for the whole project goes in `TOP_EVALUATION.md`. Each states four things clearly: which decision is checked, how large the scope is, what method is used, and how passing is judged.

It does not record results. Results are state and stay in test output, CI or reports; milestone-level conclusions go into DEVLOG; if a check fails, judge which decision of which node the problem lies in, and go back and fix it there. The tests, scripts and evaluation sets used to run checks go wherever is natural in the codebase.

Decisions that can be written as lint, type constraints or tests should be written that way as far as possible, so they hold without relying on the Agent's self-discipline. But a check enforces a decision and cannot replace the decision itself: the decision and its reasons are still written in the node, the check is only a means of holding it, and next to the decision it says which check holds it. The order can only be decision first, then check: you can write it into the documents first and add the check later, but not the other way round. With a check that has no decision, later people do not know why it exists, so they cannot judge when it should change or when something is an exception; worse, a carefully made check and a casually added one look exactly the same, and a check blocks changes directly, carrying more authority than a sentence in a document. So adding a check is adding a decision, and like any other decision it needs a person's approval, or must fall within the scope handed to the Agent; when the Agent makes a mistake and wants to add a check, it submits a proposal first.

Design checks top-down: derive observable properties from the decisions that really matter, rather than checking only what is easy to test. Run them bottom-up: do cheap, deterministic, local checks first, then large-scale ones; passing at a lower level is only evidence and cannot directly replace judgment at a higher level.

## MukiCheck: The Health of the Documents

Every MukiDoc project comes with this set of checks, so projects do not have to write their own:

1. Duplication: the same rule appears in two places.
2. Mismatch: a rule in the documents disagrees with the code's behavior, or two documents contradict each other.
3. State mixed in: sentences such as version numbers, counts, file lists, progress.
4. Not approved: a formal document was changed again after a person approved it, or a new node appeared that no person has approved.
5. Wrong structure: folders do not match the architecture tree, or a block marked "not designed" contains documents.
6. Checks without a source: rules held by lint, type constraints or tests have no corresponding decision in the documents.
7. Handover: whether a new Agent with no conversation history, reading only the documents, can correctly answer what the project is, why, how it is composed, and which nodes a change in requirements will touch, and say it is unsure where the documents are silent instead of filling in itself.

This set of checks is run periodically by an independent Agent: with a clean context, looking only at the rules, unaffected by the biases of whoever wrote the documents. It writes no new content; it only organizes the problems it finds into one small change and hands it to a person. So the documents keep basic health without relying on the writer's self-discipline or entirely on people reviewing them.
