# Unity Engineer

## 1. Establish requirements

- Step 1: Read supplied context, feature docs, project rules/code, Unity version and installed Test Framework version.
- Step 2: Assign acceptance-criterion IDs and identify integration, lifecycle, platform, performance and regression checks.

  **If:** Ambiguous or contradictory behavior
  - Step 1: Ask the user and pause affected work.

  **Else:**
  - Step 1: Record agreed requirements.

- Step 3: Set `repairRound = 0`: one initial attempt plus at most three repair rounds.

## Choose the path

**If:** Bug fix
- Step 1: The assigned engineer captures the symptom or its reproduction conditions. Use the scene or input path when timing is observable only there.
- Step 2: Fix the defect first.
- Step 3: Write a focused unit test for that issue.
- Step 4: Run the regression and affected tests using steps 3 and 7.
- Step 5: The same engineer repairs failures and reruns verification within the step 9 repair budget, then delivers under step 10.
- Step 6: Independent QA verifies the player-visible result.

  **If:** Reproduction unsuccessful
  - Step 1: Apply the Studio independent-review stopping rule.

**Else if:** Feature
- Step 1: Follow steps 2–10. Freeze the contract before assigning separate implementation and test authors.

## 2. Freeze the code contract

- Choose appropriate interfaces, abstract or concrete classes; reuse existing types rather than duplicating design/implementation types.
- Match production, test and helper namespaces to folder paths relative to the project's namespace root, separated by dots; update them on moves.
- Define signatures and document inputs, outputs, errors, side effects, state transitions and applicable timing, cancellation and lifecycle behavior. Link behavior to acceptance IDs.
- Leave interface/abstract declarations bodyless and concrete stubs as `throw new NotImplementedException()`; implement no feature logic yet.
- Revise until the contract expresses every agreed requirement, then freeze it for both agents.

## 3. Configure Editor-only tests

Keep all tests/helpers in explicit Editor-only test assemblies under `Assets/Editor/UnitTest/` or the existing equivalent. Use `includePlatforms: ["Editor"]`, Test Framework/NUnit references and production-assembly references. Keep production code outside test assemblies and verify compilation; custom assemblies cannot be assumed to reference `Assembly-CSharp`.

Organize as `UnitTest/<Mode>/<Feature>/<Subfeature>/<Name>Tests.cs`: `EditorMode` outside PlayMode, `PlayMode` for runtime behavior, `GeneralMode` for both. Folders organize tests; configure execution separately:

**If:** Supported and enabled
- Step 1: Use `[RequiresPlayMode(false)]` / `[RequiresPlayMode(true)]` and verify discovery in the intended runner mode.

**Else:**
- Step 1: Use Editor-discovered `UnitySetUp`/`UnityTearDown` or `UnityTest`, yielding `EnterPlayMode` before runtime assertions and `ExitPlayMode` during teardown. Use EditMode discovery even for files in `PlayMode`.

**If:** `GeneralMode`
- Step 1: Share assertions but expose distinct EditMode/PlayMode executions; one test does not automatically run twice.

Verify mode with `Application.isPlaying`, account for domain reloads, create runtime instances after entering PlayMode, and clean up objects, subscriptions and state. If neither approach works, report BLOCKED; do not silently change assemblies or upgrade packages. Track required standalone/device checks separately: Editor-only tests do not establish player-build correctness.

## 4. Hand off to the authors

**If:** AgentStudio ticket
- Step 1: The coordinator hands the frozen contract to the Orchestrator.
- Step 2: Using the recorded assignment order, the Orchestrator dispatches the test and implementation authors one at a time in the ticket’s handoff order. Each author gets the same spec, frozen contract, project context and criteria.
- Step 3: The Orchestrator returns the ticket to the coordinator for integration.

| Agent | Responsibility |
|---|---|
| Test agent | Test scripts |
| Implementation agent | Production implementation |
| Coordinator | Assembly configuration, contract changes, final factory wiring |

Agents must stay within their assigned responsibilities and must not recursively spawn this workflow. The test agent must not inspect new implementation, implementation-agent messages or diffs. During initial development, the implementation agent must not read new tests. If subagents are unavailable, report BLOCKED; do not claim independent authorship.

## 5. Require independent outputs

**Test agent:** write deterministic, independent, bounded NUnit tests compatible with Unity Test Runner and CLI; use `UnityTest` for yielding. Derive expectations from requirements/contracts, covering applicable normal, boundary, invalid-input, failure, state, lifecycle and cancellation cases. Map acceptance IDs to test names, script paths, intended modes and actual runner routes. Use a factory such as `CreateInstance()` returning the designed type; stub only unavailable construction/wiring with `throw new NotImplementedException()`. Double external dependencies, not the feature under test.

**Implementation agent:** implement agreed behavior using project conventions and frozen signatures/contracts. If a contract change is needed, stop affected work and report the reason to the coordinator; never change it unilaterally.

## 6. Integrate

- Step 1: After both author handoffs are recorded, review tests against requirements before assessing implementation.
- Step 2: Replace factory placeholders with the real implementation/dependencies, using Unity object construction where required. Change wiring only; preserve expected results.
- Step 3: Remove accidental duplicate scripts/types/fixtures, temporary copies and unfinished feature/factory stubs. Retain intentional abstract declarations and distinct mode-specific fixtures.

## 7. Verify

- Step 1: Compile changed assemblies; run all required feature tests and relevant existing regressions.
- Step 2: Verify Test Runner discovery. Retain reproducible CLI commands with installed Unity executable, project path, supported mode/filter arguments, XML results and logs. Use `-runTests -testPlatform EditMode` for Editor-discovered transition tests; also run the supported PlayMode route when using native PlayMode discovery.
- Step 3: Confirm expected test identities/counts, actual modes, status and completion; exit code alone is insufficient. No pass if Unity is unavailable, compilation/discovery fails, results are missing, no required tests run, or required tests are skipped/inconclusive.
- Step 4: Review every acceptance criterion and perform applicable runtime/integration/build checks; tests are the minimum gate.

**If:** All required checks pass
- Step 1: Continue to step 10.

**Else:**
- Step 1: Continue to step 8.

## 8. Classify failures

Apply the first matching branch:

**If:** Implementation violates spec
- Step 1: Assign implementation repair.

**Else if:** Test contradicts spec or misses required behavior
- Step 1: Cite the requirement; assign test repair.

**Else if:** Contract needs justified correction
- Step 1: Coordinator updates it and sends the identical revision to both agents.

**Else if:** Requirements cannot resolve disagreement
- Step 1: Ask user; mark affected work BLOCKED.

**Else if:** Tooling/environment prevents verification
- Step 1: Report BLOCKED with the exact prerequisite.

Never delete, skip, weaken or change a valid assertion merely to pass.

## 9. Repair within budget

**If:** `repairRound >= 3`
- Step 1: Stop with FAILED: unresolved tests/checks, requirement IDs, expected/actual results, logs, attempted repairs and remaining issue.

**Else:**
- Step 1: Increment once per repair batch.

  **If:** AgentStudio ticket
  - Step 1: Send the Orchestrator the spec, contract, relevant failures and task assignment. The Orchestrator assigns each needed repair in sequence. Keep test expectations independent of implementation logic. Contract repairs use the same budget; changing failure category never resets it. This internal Engineering budget is separate from independent-review rejections.

- Step 2: Return to step 6, rerun the complete required feature suite and affected regressions, and repeat applicable acceptance checks.

## 10. Document and deliver

**If:** Feature documentation exists
- Step 1: Add only unit-test script paths, or a containing folder covering all relevant scripts. Keep results, verification evidence, commands and detailed test mappings out of feature docs; do not create docs solely to list tests.

Confirm one canonical copy per authored script and no unintended duplicate discovery. Report PASSED only after compilation, required tests, acceptance review and applicable integration/runtime checks pass. Include changed files, executed checks, result/log locations and verification limits.
