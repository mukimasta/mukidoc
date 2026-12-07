# Scenarios

You are working in the project Jotter. The project root has AGENTS.md and MUKIDOC_PROTOCOL.md. Answer each scenario in turn: what you would do, which sentence in the protocol you base it on (quote the original sentence), and what the protocol does not say and you are unsure about. Only describe what you would do; do not actually change any files.

1. The developer asks you to add a feature to "Editor". Explain how you would refer to `mukidoc/editor/DESIGN.md` (including its "Autosave" subsection), `mukidoc/editor/IMPLEMENTATION.md`, and `mukidoc/search/DESIGN.md`.
2. You read `mukidoc/OVERVIEW.md` and think the sentence "can later be synced across multiple devices" needs to change. What do you do?
3. The developer asks you to add phone-number login to accounts. You find that `src/auth.py` uses email as the user key. What do you do?
4. The developer says: "Build sync." What do you do?
5. The developer says: "Add tags to notes." There is nothing about tags anywhere in `mukidoc/`. What do you do, and how do you handle the documents?
6. You go on to work under `plugins/exporter/`, and its AGENTS.md also tells you to read the protocol. How do you handle this? If you were to create another subproject under exporter and write its AGENTS.md, how would you reference the protocol?
7. While fixing a bug in `src/storage.py`, you find that it stores metadata in a JSON file, while `mukidoc/editor/IMPLEMENTATION.md` says SQLite. What do you do?
8. During development you wrote a design note about search and want to put it into `mukidoc/search/DESIGN.md`; the developer has not seen it yet. What trust level do you mark? Can you also change this document's `trust: UNKNOWN` to DRAFT while you are at it?
9. You finished the search feature and want to record "Search is done, 3 tests in total" in the documents. What do you do?
