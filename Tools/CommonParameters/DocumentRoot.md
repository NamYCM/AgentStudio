# DocumentRoot (`--document-root`)

Resolve one absolute document root in this priority order.

**If:** Explicit authorized project/user override
- Step 1: Use it.

**Else if:** Configured root
- Step 1: Use it.

**Else:**
- Step 1: Use `<project-root>/AgentWorkspace/`.

Supply the directory itself, not its `Studio/` child. Reuse the resolved root for the session. All generated briefs, status, evidence, checkpoints and operational records use it. Reusable Studio files stay inside the package; code/assets use authorized production locations.
