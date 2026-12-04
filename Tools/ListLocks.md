# ListLocks

List active visible lock records in Studio/Locks; no request ID needed. Returns locks with file path, owner, process, host, operation, timestamp. Do not remove a lock without verifying the owning process is stopped.

```powershell
python -B "<studio-root>/Tools/list_locks.py" --document-root "<document-root>" --input "<input-json-path>"
```

- `--document-root`: [DocumentRoot](CommonParameters/DocumentRoot.md).
- `--input`: UTF-8 JSON file path or pipe one UTF-8 JSON object on stdin; use `{}` (no request ID required). Do not read Python source.

**If:** Exit 0 / `status: ok`
- Step 1: Treat the tool call as successful.

**Else:**
- Step 1: Correct the invocation or reconcile inaccessible lock records; never assume a process stopped.
