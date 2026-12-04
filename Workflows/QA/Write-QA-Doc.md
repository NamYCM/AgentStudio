# Write QA Doc

- Step 1: Resolve the document root using [Get document root](../../Tools/CommonParameters/DocumentRoot.md).

  **If:** `QADoc/README.md` exists
  - Step 1: Use its feature guide and linked fixture or trace helpers.
  - Step 2: Consult an older harness when the guide leaves a gap.

  **Else:**
  - Step 1: Discover the feature directly.

- Step 2: After testing each feature, create or update `QADoc/<feature>/<subfeature>/README.md`; omit unnecessary subfeature levels. Cover every feature tested in this assignment.
- Step 3: Write prerequisites, starting state, exact launch/test commands, navigation, clicks/inputs, expected behavior per check and reset steps using explicit Step labels and If/Else for alternate flows. Link reusable fixture and trace helpers used by that procedure.

  **If:** Testing is command-only
  - Step 1: Document commands and expected behavior.

  **Else:**
  - Step 1: Include interaction steps.

- Step 4: Document how to execute each step.

  **If:** Automation cannot perform a step
  - Step 1: Include the manual procedure and required access.

  **Else:**
  - Step 1: Document the usable method.

  Omit execution results, logs and run history; normal review evidence stays in existing task records.

- Step 5: Create or update `QADoc/README.md` with feature names and relative guide links.

  **If:** An area needs an intermediate index
  - Step 1: Link it and its children.

- Step 6: Verify affected procedures and links. Include guide paths in the QA handoff.
