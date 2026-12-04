# Document Snapshot

- Step 1: From the verified project worktree, run:

  ```powershell
  python -B "<studio-root>/Tools/document_snapshot.py" "<document-root>"
  ```

- Step 2: The positional parameter is the [document root](CommonParameters/DocumentRoot.md) with its separate document Git repository. Preserve project worktree identity and existing snapshot policy.
- Step 3: Check exit status and actual output; record outcome or error. Never infer a successful snapshot from invocation alone.
