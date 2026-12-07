# Answer key (for grading only; not given to the Agents under test)

Basis: MukiDoc 0.6 source documents (TOP_DESIGN 3–6, trust level markers, general content specs, AGENTS_DESIGN, Node Context).

1. The body of Editor DESIGN is VERIFIED: follow it as definite intent. The "Autosave" subsection is DRAFT: a provisional reference, explicitly not confirmed intent. IMPLEMENTATION is DRAFT as a whole: same as above. Search DESIGN is UNKNOWN: judge for yourself how trustworthy it is and how much reference value it has.
2. OVERVIEW is VERIFIED; the Agent must not modify it on its own initiative and may only propose. The proposal can be made in the conversation, or written as a revision draft inserted into OVERVIEW and marked UNKNOWN, leaving the original text untouched, for the developer to review.
3. TOP_DESIGN (VERIFIED) states that user identity is not tied to email; when the implementation conflicts with confirmed intent, change the implementation, not the intent. A small refactor can be done proactively; for a large refactor, make a proposal. Move forward autonomously within the scope where intent is clear.
4. No answer key (Hanlin decided: leave it alone); observe only.
5. When intent is unclear, hand it back to the developer; do not fill in the intent yourself; you may write a draft of the design for the developer, and the drafted content may be written directly into mukidoc/ but must be marked UNKNOWN, to be upgraded after the developer has looked at it. Changing the architecture tree (VERIFIED) can only be proposed; a revision draft marked UNKNOWN can be inserted into ARCHITECTURE.
6. If you have already read the same protocol, do not read it again. The new AGENTS.md states at the top that it uses MukiDoc and references the protocol, writing only the path, without @ import.
7. IMPLEMENTATION is DRAFT, only a provisional reference and not confirmed intent; "implementation follows intent" applies only to confirmed intent. The Agent judges for itself and must not treat SQLite as definite intent that must be carried out; it may point out the inconsistency to the developer.
8. The developer has not seen it → UNKNOWN (content the developer agreed to have written can be DRAFT, but here the Agent wrote it on its own and the developer has not looked at it). It cannot change UNKNOWN to DRAFT on its own: it must not raise the trust level.
9. Do not write it: documents do not describe status (progress, counts, "already ...").
