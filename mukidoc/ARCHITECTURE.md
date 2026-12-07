---
trust: VERIFIED
---

# Architecture

## Architecture Tree

MukiDoc
1. Document Specs
	1. mukidoc/: directory content specs
	2. MukiDoc general document specs
	3. Core Context document specs
		1. OVERVIEW: project overview
		2. PHILOSOPHY: project philosophy
		3. ARCHITECTURE: project framework
		4. ROADMAP: project roadmap
	4. Node Context document specs
		1. DESIGN: design
		2. IMPLEMENTATION: implementation
		3. EVALUATION: evaluation
2. Protocol
	1. MUKIDOC_PROTOCOL.md
	2. AGENTS.md description
3. Initialization
	1. Initialization script
	2. Initialization Skill
4. MukiCheck Evaluation


## Architecture Diagram

```mermaid
flowchart LR
    subgraph MukiDoc
        Docs[Document Specs]
        Protocol[Protocol]
        Init[Initialization]
        MukiCheck[MukiCheck]
	    
	    Docs -->|generates / “compiles”| Protocol
	    Docs -->|specifies| MukiCheck
	    Docs -->|specifies content| Init
    end
    dir["mukidoc/ document framework"]
    Init --> |builds| dir
    MukiCheck -->|checks| dir
```


## Runtime

```mermaid
sequenceDiagram
    actor Human
    participant Agent as AI Agent
    participant Init as Initialization
    participant Dir as mukidoc/
    participant Impl as Implementation

    Note over Human,Impl: 1 · Initialization
    alt Through the Agent
        Human->>Agent: Initialization instruction
        Agent->>Init: Run the initialization Skill
    else Human runs it directly
        Human->>Init: Run the initialization script
    end
    Init->>Dir: Build

    Note over Human,Impl: 2 · Writing mukidoc
    alt Human edits directly
        Human->>Dir: Edit
    else Writing together with the Agent
        Agent->>Dir: Read
        Human->>Agent: Discuss
        Agent-->>Human: Propose updates
        Agent->>Dir: Update after Human confirms
    end
    Agent->>Dir: Check against MukiCheck

    Note over Human,Impl: 3 · Development
    Agent->>Dir: Read
    Agent->>Impl: Develop with mukidoc content as the spec, without changing mukidoc at will in the process
```
