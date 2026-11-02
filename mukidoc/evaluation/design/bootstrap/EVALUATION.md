# Bootstrap Evaluation

### Claim

Bootstrap deterministically establishes the fixed skeleton and preserves existing project content; differences in the protocol and the entry point are classified accurately, an existing project entry point is never rewritten, replacement and migration happen only through an explicit choice, and a recoverable copy of the original file is kept. The standalone-distributed Skill does not depend on the MukiDoc source repository.

### Scope

Covers local file bootstrap, version comparison, entry-point classification and legacy migration, backup and replacement, resource bundle integrity and standalone script execution. It does not verify old-document migration or real business operation, and does not treat program-parameter tests as evidence that an Agent correctly asks the user in conversation.

### Method

Run the real commands in an isolated temporary project, compare the complete file contents before and after the operation, and check the fixed directories, skeleton documents and the optional items that were not created. Construct older-version, same-version-modified, unversioned and newer-version protocols, covering default preservation and explicit replacement. Construct project entry points and legacy protocol entry points, both byte-identical and modified, covering default preservation and explicit migration; construct a target whose mukidoc/ is a separate Git repository. Copy the whole Skill to a separate location and run it again. Resource export consistency and Skill structure are checked separately.

### Oracle

1. A new project has the complete fixed skeleton, with no optional empty documents or MukiCheck; MUKIDOC_PROTOCOL.md is byte-identical to the built-in protocol and AGENTS.md to the entry-point template.
2. Repeated runs do not modify existing files, including user content and empty documents; a missing skeleton is filled in.
3. An existing protocol is not overwritten by default, and version and content states are distinguished correctly; downgrading from a future version is refused. An existing project entry point is never rewritten, and the result is pending when it does not mention the protocol.
4. An explicit update keeps a complete backup of the old file and leaves other documents unchanged; replacement is refused if the original file has changed since review.
5. Preview writes nothing; path conflicts and a corrupted resource bundle raise errors before any write, and nothing can be written elsewhere through a managed symbolic link.
6. A standalone Skill directory can run bootstrap, without runtime dependencies on the source repository.
7. Only a legacy protocol entry point that matches a released version byte for byte can be migrated after explicit confirmation, and migration keeps a complete backup; a modified legacy protocol is refused. When mukidoc/ is a separate Git repository, nothing is written.

### Evidence This Round

On 2026-11-01, Skill 0.3.0 / protocol 0.3.0 ran `python3 -B -m unittest discover -s tests -v` in a local temporary directory, and all 25 tests passed. Beyond the earlier coverage, the new tests cover an existing project entry point staying byte-identical, recognizing a released legacy protocol entry point and migrating it after confirmation, migrating an entry point that holds the current protocol in the same way, refusing to migrate a modified legacy protocol, refusing a migration with a missing or wrong review fingerprint, and writing nothing when mukidoc/ is a separate Git repository. Preservation of existing files was checked by bytes and modification time; backups were compared by bytes.

`scripts/sync_skill_assets.py --check` passed, with the root protocol, the packaged protocol and all template checksums consistent. The Skill Creator's `quick_validate.py` passed (the PyYAML the validator depends on came from a temporary uv environment, while the bootstrap script itself still uses only the standard library). Two real targets were also rehearsed with `--dry-run`, and neither was written to: mukimate's AGENTS.md was recognized as the byte-identical 0.2.0 protocol and awaits confirmation to migrate; MukiIntelligence was refused because its mukidoc/ is the English repository.

The behavior of the Skill in a real conversation, discovering an older protocol, showing the actual differences and waiting for the user's choice, still needs independent verification.
