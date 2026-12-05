# Document Snapshot

- Step 1: From the verified project worktree, run with the [document root](CommonParameters/DocumentRoot.md) (its separate document Git repository).

  ```powershell
  python -B "<studio-root>/Tools/document_snapshot.py" "<document-root>"
  ```

- Step 2: Check exit status and actual output; record outcome or error. Never infer a successful snapshot from invocation alone.
