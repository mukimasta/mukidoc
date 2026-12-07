---
trust: VERIFIED
---

## Trust Level Markers

### Trust Levels

MukiDoc divides document content into three trust levels, and uses markers to express how trustworthy the alignment between the content and the developer's real intent is.

1. VERIFIED: content written by the developer personally, or fully reviewed and confirmed by the developer. The Agent should follow it as firm project intent.
2. DRAFT: a draft written by the developer, or content written by the Agent with the developer's vague agreement but not yet fully reviewed by the developer. The Agent should refer to it as a provisional spec, but must be clear that it is not intent the developer has confirmed.
3. UNKNOWN: content the developer has not looked at, or content whose trust level cannot be determined. By default the Agent treats it as information of unknown trust and should judge its trustworthiness and reference value itself.

### Marker Granularity

1. Document level: declared by the trust field in the Markdown YAML frontmatter, applying to the whole document. (`trust: _LEVEL_`)
2. Heading level: declared by a marker at the end of a heading, applying to everything under that heading. (`## _TITLE_ [_LEVEL_]`)
3. Inline level: declared by an inline marker.
	1. `_CONTENT_ [_LEVEL_: _CONTENT_] _CONTENT_`
	2. `[_LEVEL_] _CONTENT_ [/_LEVEL_]`

### Inheritance and Override

1. Content without an explicit marker inherits the trust level of its nearest enclosing level.
2. An explicit marker at a lower level overrides the marker above it.
3. The scope of a heading-level marker ends at the next heading of the same or higher level.
4. Content with no trust level defaults to UNKNOWN.

### Markers and Edit Permissions

1. VERIFIED can only be written by the developer or written with the developer's explicit agreement; the Agent may not change it on its own initiative, only propose.
2. Content the Agent writes with the developer's agreement should be marked DRAFT.
3. Content the Agent produces without the developer's agreement should be marked UNKNOWN.
4. The Agent may change DRAFT and UNKNOWN content on its own initiative.
5. The Agent may not raise the trust level of content by inheriting an upper-level marker, moving content, deleting markers or similar means.
6. Meaning-preserving transformation, such as translation, may be regarded as not changing the trust level.
7. [DRAFT] The Agent's proposals for VERIFIED content can be written as a revision draft inserted into the VERIFIED document and marked UNKNOWN; the original text stays unchanged, and the developer reviews it and decides whether to adopt it. [/DRAFT]

### Scope

1. Trust level markers apply only to MukiDoc documents (`mukidoc/`), not to other content inside or outside the project.
2. External information defaults to UNKNOWN.
