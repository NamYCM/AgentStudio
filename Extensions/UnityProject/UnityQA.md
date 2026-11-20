# Unity QA

1. Follow global QA and its local supplement. Read approved criteria, Unity version, available tools and relevant QADoc guides. Ask the assigning controller about unclear behavior; pause dependent checks.
2. Acquire the project's Editor lease under Studio ownership rules, coordinating handoff if occupied. Verify project identity and starting scene before opening/using it.
3. Discover commands with `uloop --help` and `uloop list`. Enter Play Mode, navigate to the feature and check normal, boundary and regression cases against approved criteria.
4. Observe screenshots, logs and state. Verify interactions with player input; use fixtures for prerequisites. Where uloop cannot reach/test a feature, try available input, Editor, test-runner or application automation.
5. Report observed findings through QA handoff. For unverifiable required checks, report BLOCKED with a manual procedure. Run required player/device checks separately.
6. After each feature, follow global QA documentation rules: save reusable launch, navigation, input, expected behavior and reset procedures in QADoc, excluding results.
7. Restore test state, exit Play Mode as appropriate, release the Editor and submit independent review.
