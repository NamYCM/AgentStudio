# Workflow records

All state lives at the [resolved document root](CommonParameters/DocumentRoot.md), never inside the Studio package:

```text
Studio/
  Setup.json
  Locks/<path-hash>.json
  Requests/<request-id>/
    Request.json
    Intake.json
    History.jsonl
    Messages/<message-id>.json
    Assignments/<assignment-id>.json
    Tickets/<ticket-id>/
      Ticket.json
      Assignments/<assignment-id>.json
```

Use [SaveSetup](SaveSetup.md) for observed configuration changes. Never hand-edit Setup.json. Request-level assignments are PM intake and authorized helpers. Ticket assignments own state, worker identity, results and checkpoints. Ticket owns dependency IDs, ordered assignment IDs, acceptance and review count. Intake owns PM/owner decisions. Messages own AI-authored content, routing and handling state. Approved specs and ticket documents retain canonical scope, design and evidence; do not duplicate operational state. Preserve decision authority, configured/observed settings and reviewer independence with actual evidence. Use stable IDs; Markdown links to the file plus JSON Pointer (e.g. `/assignmentOrder`); do not depend on editor-specific line anchors.

**If:** Troubleshooting locks
- Step 1: Use [List Locks](ListLocks.md) or inspect Locks/.
- Step 2: Verify the owning process stopped before clearing a potentially active lock. Never clear it based on age alone.

**If:** Crash between writes
- Reconcile against observed state.

Do not delete historical or pending evidence. Follow individual tool guides for mutation and read only relevant records.
