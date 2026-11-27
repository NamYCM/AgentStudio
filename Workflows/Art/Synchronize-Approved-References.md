# 4. Synchronize approved references

Use this table when adding references, changing sources, renaming, deleting or recovering interrupted work. Atomic JSON replacement provides neither a cross-file transaction nor concurrent-writer protection. Checkpoint enough pending state to resume.

| Event | Required sequence |
|---|---|
| First owner-approved asset | Record exact approval; choose category; copy the approved image or prepare an approved faithful preview into `References/<category>/`; verify it; add entry; update category overview; validate. If registration fails, repair and retry; an unregistered copy does not confer approval. |
| Source content changes | Set `pending_source_change` before editing; retain the prior approved reference. Review the candidate and obtain owner approval of the exact replacement. Publish and verify replacement references, update metadata, clear the flag, then validate. Remove superseded copies only when authorized and unused by other entries. |
| Source-only rename | Perform the authorized rename through the project's asset workflow; update the exact old path with `update --new-source-path`. Preserve pending state and approval only if content is unchanged; validate. |
| Reference rename or category reassignment | Prepare destination copies first; save the full old entry. Update reference paths, or remove the old entry and add it to the new category. On failed addition, restore the saved entry through the tool. Keep the saved record until validation succeeds; only then remove authorized obsolete copies unused by other entries. |
| Authorized source deletion | Save the entry in the task checkpoint; delete the authorized source with its owner, remove the entry, and remove unshared corresponding references. Confirm paths and validate. Retain historical references only on explicit owner instruction, documenting purpose and source status rather than keeping a misleading live entry. |
| External change or interruption | Inspect source, approval evidence, references and JSON. Mark changed content pending; ask about uncertain versions/intent. Repair only the affected gap by restoring the last confirmed approved state or finishing the approved operation, then validate. Never infer approval, recreate deliberately deleted sources or automatically delete unmatched files. |
