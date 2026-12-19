---
trust: DRAFT
---

# Top Design

1. The Chinese version is the only source; the English version is only a translation: two languages evolving separately soon diverge, and a single bilingual repository would mean maintaining every document twice. Daily thinking and iteration happen in the Chinese repository; after each Chinese release, the English repository is synced as a whole by translation, and the commit names the corresponding Chinese version.

2. MukiDoc has only one version number.

3. Intent belongs to the developer, implementation belongs to the Agent: within the scope where intent is clear, the Agent moves forward on its own and decides the implementation approach, debugging and task breakdown; when intent is unclear or needs to change, it hands back to the developer.

4. Implementation follows intent: when the implementation conflicts with confirmed intent in MukiDoc, change the implementation, not the intent. The direction of dependency is that the implementation follows the developer's intent, not the other way round.

5. Refactor proactively to fit intent: the Agent may do small refactors on its own initiative and propose large refactors, rather than accommodating established facts. Code is cheap; refactoring early costs far less than the rigidity that accommodation creates.

6. When documents are missing or wrong, propose to the developer: the Agent does not fill in intent itself, but proposes updates to the developer: the proposed content can be written directly into `mukidoc/`, but must be marked UNKNOWN, and the developer raises the trust level after looking at it. Filling in by itself is exactly where drift comes from.

7. [VERIFIED] MukiDoc projects use Git for version control by default: intent documents record only current intent and do not keep past narration; evolution history is recorded by Git, and changes can be rolled back at any time when refactoring or mistakes happen.[/VERIFIED]
