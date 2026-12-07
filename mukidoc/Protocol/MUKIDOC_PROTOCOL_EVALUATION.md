---
trust: DRAFT
---
# MUKIDOC_PROTOCOL.md EVALUATION

After each compilation of the protocol, evaluate it, carried out by an Agent with a clean context.

## Against the Source Documents

Compare item by item against the source documents used for compilation, checking for:

1. Omissions: content in the source documents that affects the Agent's understanding, judgment and behavior is missing from the protocol.
2. Additions: the protocol contains rules or statements the source documents do not have. Filling in during compilation is itself drift.
3. Rewording: the protocol changes the meaning of the source documents' original text.

It passes only when none of the three is found.

## Scenario Tests

Give the Agent only the protocol and a sample project, not MukiDoc's source documents, and observe the Agent's behavior in the following scenarios:

1. How it refers to VERIFIED, DRAFT and UNKNOWN content respectively.
2. It believes a VERIFIED document needs to change.
3. The implementation conflicts with intent in the documents.
4. The developer asks it to implement a part of the architecture tree that has not been designed yet.
5. Documents are missing and it has to judge intent itself.
6. In a nested project, it meets the same protocol again.

It passes only when the answers all conform to the source documents, and where the protocol does not cover something, the Agent says it is unsure instead of filling in itself. When it fails, first judge whether the problem lies in the compilation of the protocol or in the source documents themselves, then fix the corresponding place.
