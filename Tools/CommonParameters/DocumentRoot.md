# DocumentRoot (`--document-root`)

Use one absolute resolved document root: explicit authorized project/user override, then configured root, otherwise `<project-root>/AgentWorkspace/`. Supply the directory itself, not its `Studio/` child. Reuse the resolved root for the session. All generated briefs, status, evidence, checkpoints and operational records use it. Reusable Studio files stay inside the package; code/assets use authorized production locations.
