---
trust: VERIFIED
---
# General Content Specs DESIGN


**Principles:**

MukiDoc records only the developer's intent: what the project should become, why it is done this way, and the specific design decisions with their reasons.

**Do not describe state**, such as version numbers, counts, file lists, progress, "already ...".

**Do not describe the implementation**: what can be seen in the code is not written. Once state changes, the document is out of date; describing the implementation swells the document into a copy of the code and also confuses the existing implementation with intent.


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
