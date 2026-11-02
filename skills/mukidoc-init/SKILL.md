---
name: mukidoc-init
description: Bootstrap or complete a project's fixed MukiDoc directories and skeleton documents, install the bundled protocol MUKIDOC_PROTOCOL.md and the AGENTS.md entry point, and detect older protocol versions so the user can decide whether to update. Use when the user asks to bootstrap, adopt, or complete the MukiDoc skeleton, or to update the MukiDoc protocol; it does not rewrite project knowledge, migrate old documents, or handle day-to-day development.
metadata:
  version: "0.3.0"
---

# MukiDoc Init

Build the structure with the bundled script. Do not have the model regenerate the protocol or the entry point, or invent a separate bootstrap routine. This Skill, its script and its assets can be copied as a unit and do not depend on the MukiDoc source repository or any online service. Requires Python 3.9 or newer; no third-party runtime dependencies.

## Bootstrap

1. Determine the target project directory from the user's request; when the user means the current project, use the current working directory. If the target is still ambiguous, clarify first, and never mistake the Skill's install directory for the project directory.
2. Locate `scripts/init_mukidoc.py` next to this SKILL.md and call it with the absolute target path:

   ```sh
   python3 /absolute/path/to/mukidoc-init/scripts/init_mukidoc.py /absolute/path/to/project
   ```

   If the user only wants a preview, add `--dry-run`; nothing is bootstrapped. Quote paths that contain spaces.
3. Read the script's JSON result and report what was created, preserved, and still needs a decision. If the script fails, diagnose the actual error; do not work around the safeguards with an overwriting write. An I/O error may leave a partially created skeleton or a backup, so never claim an automatic rollback.

The script creates the fixed directories and skeleton documents, puts `.gitkeep` in empty directories, gives skeleton documents only a title, copies the complete protocol into `MUKIDOC_PROTOCOL.md`, and, when `AGENTS.md` is missing, writes the entry-point template that only points to the protocol. Existing documents and code are preserved. It does not write product facts, create optional documents, Areas, Evaluation Suites or MukiCheck, and it does not migrate documents. If the target's `mukidoc/` is already a separate Git repository, the script refuses to run and leaves it to the user to rename it or choose another location.

## Protocol and entry point

`MUKIDOC_PROTOCOL.md` belongs to MukiDoc and is updated as a whole with each version; `AGENTS.md` belongs to the project, opens by saying to read the protocol first, and then sets out the project's own rules. The script manages only the protocol file; an existing AGENTS.md is replaced only in a legacy migration the user has confirmed.

`assets/manifest.json` holds the Skill version, protocol version, skeleton manifest, template checksums, and the checksums of the older versions that kept the protocol in AGENTS.md; the complete protocol is in `assets/template/MUKIDOC_PROTOCOL.md`. The comparison is against the version shipped with this Skill, not the latest version on the internet.

### Protocol file

Handle it according to `protocol.state` in the result:

| State | Behavior |
|---|---|
| `missing` | The bundled protocol is copied in this run; dry-run only previews |
| `current` | Version and full content match; keep it and do not ask about updating |
| `older` | Explain the old and bundled versions, and ask whether to update |
| `same_version_modified` | Same version but different content; keep it, explain the differences, and do not call it outdated |
| `unversioned` | No single recognizable version; keep it and do not guess a version |
| `newer` | Keep the higher version and do not downgrade; a newer Skill is needed to provide that version |

When a replacement is needed, first read the differences between the target protocol and the bundled template, briefly describe what would actually change, and point out any local changes in particular. The default update installs the complete bundled protocol and does not semantically merge; the project's own rules belong in AGENTS.md. Tell the user the original file will be backed up in full and ask whether to replace it; if the user has already explicitly authorized this replacement, proceed without asking again. If the user declines or does not answer, keep the original file; the skeleton completion remains valid.

After an older version is confirmed, use `--update-protocol`; after an unversioned or same-version-modified file is explicitly confirmed for replacement, use `--replace-protocol`. Both must carry the original file's `protocol.sha256` from the review report:

```sh
python3 /absolute/path/to/mukidoc-init/scripts/init_mukidoc.py /absolute/path/to/project --update-protocol --expected-protocol-sha256 ORIGINAL_SHA256
```

### Entry point AGENTS.md

Handle it according to `agents.state` in the result:

| State | Behavior |
|---|---|
| `missing` | The entry-point template is written in this run |
| `project` | The project's own entry point; keep it. When `references_protocol` is false, tell the user and suggest adding the sentence about reading MUKIDOC_PROTOCOL.md first at the top |
| `legacy_protocol` | Version 0.2.0 or earlier kept the protocol itself in AGENTS.md, and the file matches `legacy_version` byte for byte; explain that migration backs up the original in full, replaces it with the entry-point template, and moves the protocol into MUKIDOC_PROTOCOL.md, then ask whether to migrate |
| `legacy_protocol_modified` | A legacy protocol with local changes; do not migrate automatically, point out where the changes are, and with the user's agreement move the project rules into the new entry point |

After a migration is confirmed, use `--migrate-agents` with the `agents.sha256` from the review report:

```sh
python3 /absolute/path/to/mukidoc-init/scripts/init_mukidoc.py /absolute/path/to/project --migrate-agents --expected-agents-sha256 ORIGINAL_SHA256
```

When the project sits inside a larger system whose upper directory has its own conventions, you may suggest naming the file that holds those conventions in the "This project" section.

### Rules shared by replacements

"Bootstrap the project" is not by itself authorization to overwrite an existing protocol or migrate the entry point. If a file changed after the review, re-check the actual differences; do not simply take the new hash to get past the check. The script saves a `<file name>.bak.*` with a timestamp and unique suffix in the target root, then replaces the file. When done, report the actual old version, new version and backup path; a replacement only updates the protocol or the entry point and does not mean the project documents have been migrated or conform to the new specification.

## Completion boundary

Bootstrap is complete when the fixed skeleton exists, existing content is preserved, and the outcome for the protocol and the entry point is clear. Bodies may contain only titles. When the result status is `initialized_pending`, state which item is still waiting for the user's decision or for someone to handle it. Do not describe a complete skeleton as complete project knowledge, a verified running system, or migrated old documents.
