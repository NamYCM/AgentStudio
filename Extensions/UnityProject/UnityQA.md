# Unity QA

## Rule
- Never use Unity in -batchmode

## Work step

- Step 1: Read approved criteria, Unity version, available tools and relevant QADoc guides.

  **If:** Unclear behavior
  - Ask the assigning controller; pause dependent checks.
- Step 2: Verify project identity and starting scene before opening/using it.
- Step 3: Discover commands with `uloop --help` and `uloop list`. Enter Play Mode, navigate to the feature and check normal, boundary and regression cases against approved criteria.
- Step 4: Observe screenshots, logs and state. Verify interactions with player input; use fixtures for prerequisites.

  **If:** uloop cannot reach/test a feature
  - Try available input, Editor, test-runner or application automation.
- Step 5: Report observed findings through QA handoff.

  **If:** Required checks unverifiable
  - Report BLOCKED with a manual procedure.

  Run required player/device checks separately.
- Step 6: After each feature, follow global QA documentation rules: save reusable launch, navigation, input, expected behavior and reset procedures in QADoc, excluding results.
- Step 7: Restore test state, exit Play Mode as appropriate and submit independent review.
