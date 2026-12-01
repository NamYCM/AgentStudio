# ListLocks

List active visible lock records in Studio/Locks; no request ID needed. Returns locks with file path, owner, process, host, operation, timestamp. Do not remove a lock without verifying the owning process is stopped.

1. Supply the described parameters as UTF-8 JSON on stdin or in an input file. Use resolved absolute roots and actual IDs.
2. Execute without reading source:

```powershell
python -B "<studio-root>/Tools/list_locks.py" --document-root "<document-root>" --input "<input-json-path>"
```

3. Parse stdout as JSON. Exit 0/status ok succeeds; otherwise reconcile the error before retrying.
