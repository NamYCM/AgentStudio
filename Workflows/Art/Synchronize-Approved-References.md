# 4. Synchronize approved references

Use the procedure matching the event when adding references, changing sources, renaming, deleting or recovering interrupted work. Atomic JSON replacement provides neither a cross-file transaction nor concurrent-writer protection. Checkpoint enough pending state to resume.

**If:** First owner-approved asset
- Step 1: Record exact approval; choose category.
- Step 2: Copy the approved image or prepare an approved faithful preview into `References/<category>/`; verify it.
- Step 3: Add entry; update category overview; validate.

  **If:** Registration fails
  - Step 1: Repair and retry.

  An unregistered copy does not confer approval.

**If:** Source content changes
- Step 1: Set `pending_source_change` before editing; retain the prior approved reference.
- Step 2: Review the candidate and obtain owner approval of the exact replacement.
- Step 3: Publish and verify replacement references, update metadata, clear the flag, then validate.
- Step 4: Remove superseded copies only when authorized and unused by other entries.

**If:** Source-only rename
- Step 1: Perform the authorized rename through the project's asset workflow.
- Step 2: Update the exact old path with `update --new-source-path`. Preserve pending state and approval only if content is unchanged.
- Step 3: Validate.

**If:** Reference rename or category reassignment
- Step 1: Prepare destination copies first; save the full old entry.
- Step 2: Update reference paths, or remove the old entry and add it to the new category.

  **If:** Addition fails
  - Step 1: Restore the saved entry through the tool.

- Step 3: Keep the saved record until validation succeeds; only then remove authorized obsolete copies unused by other entries.

**If:** Authorized source deletion
- Step 1: Save the entry in the task checkpoint.
- Step 2: Delete the authorized source with its owner, remove the entry, and remove unshared corresponding references.
- Step 3: Confirm paths and validate.

Retain historical references only on explicit owner instruction, documenting purpose and source status rather than keeping a misleading live entry.

**If:** External change or interruption
- Step 1: Inspect source, approval evidence, references and JSON.
- Step 2: Mark changed content pending; ask about uncertain versions/intent.
- Step 3: Repair only the affected gap by restoring the last confirmed approved state or finishing the approved operation, then validate.

Never infer approval, recreate deliberately deleted sources or automatically delete unmatched files.
