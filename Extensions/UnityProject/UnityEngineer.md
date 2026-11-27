# Unity Engineer

## 1. Establish requirements

Read supplied context, feature docs, project rules/code, Unity version and installed Test Framework version. Assign acceptance-criterion IDs and identify integration, lifecycle, platform, performance and regression checks. Ask the user about ambiguous/contradictory behavior and pause affected work; otherwise record agreed requirements.

Set `repairRound = 0`: one initial attempt plus at most three repair rounds.

## Choose the path

**Bug fix.** The assigned engineer captures the symptom or its reproduction conditions, fixes the defect first, then writes a focused unit test for that issue. Use the scene or input path when timing is observable only there. Run the regression and affected tests using steps 3 and 7. The same engineer repairs failures and reruns verification within the step 9 repair budget, then delivers under step 10. Independent QA verifies the player-visible result. For an unsuccessful reproduction, apply the Studio independent-review stopping rule.

**Feature.** Follow steps 2–10. Freeze the contract before assigning separate implementation and test authors.

## 2. Freeze the code contract

- Choose appropriate interfaces, abstract or concrete classes; reuse existing types rather than duplicating design/implementation types.
- Match production, test and helper namespaces to folder paths relative to the project's namespace root, separated by dots; update them on moves.
- Define signatures and document inputs, outputs, errors, side effects, state transitions and applicable timing, cancellation and lifecycle behavior. Link behavior to acceptance IDs.
- Leave interface/abstract declarations bodyless and concrete stubs as `throw new NotImplementedException()`; implement no feature logic yet.
- Revise until the contract expresses every agreed requirement, then freeze it for both agents.

## 3. Configure Editor-only tests

Keep all tests/helpers in explicit Editor-only test assemblies under `Assets/Editor/UnitTest/` or the existing equivalent. Use `includePlatforms: ["Editor"]`, Test Framework/NUnit references and production-assembly references. Keep production code outside test assemblies and verify compilation; custom assemblies cannot be assumed to reference `Assembly-CSharp`.

Organize as `UnitTest/<Mode>/<Feature>/<Subfeature>/<Name>Tests.cs`: `EditorMode` outside PlayMode, `PlayMode` for runtime behavior, `GeneralMode` for both. Folders organize tests; configure execution separately:

- If supported and enabled, use `[RequiresPlayMode(false)]` / `[RequiresPlayMode(true)]` and verify discovery in the intended runner mode.
- Otherwise use Editor-discovered `UnitySetUp`/`UnityTearDown` or `UnityTest`, yielding `EnterPlayMode` before runtime assertions and `ExitPlayMode` during teardown. Use EditMode discovery even for files in `PlayMode`.
- For `GeneralMode`, share assertions but expose distinct EditMode/PlayMode executions; one test does not automatically run twice.

Verify mode with `Application.isPlaying`, account for domain reloads, create runtime instances after entering PlayMode, and clean up objects, subscriptions and state. If neither approach works, report BLOCKED; do not silently change assemblies or upgrade packages. Track required standalone/device checks separately: Editor-only tests do not establish player-build correctness.

## 4. Hand off to the authors

For an AgentStudio ticket, the coordinator hands the frozen contract to the Orchestrator. Under `Workflows/Art.Engineering.Game-Design.Orchestrator.Project-Manager.QA/Ticket-Dispatch.md` in the resolved Studio root, the Orchestrator dispatches the test and implementation authors one at a time in the ticket’s handoff order, then returns the ticket to the coordinator for integration. Each author gets the same spec, frozen contract, project context and criteria. Preserve these ownership boundaries in the shared workspace.

| Owner | Files/responsibility |
|---|---|
| Test agent | Test scripts |
| Implementation agent | Production implementation |
| Coordinator | Assembly configuration, contract changes, final factory wiring |

Agents must stay within their files and must not recursively spawn this workflow. The test agent must not inspect new implementation, implementation-agent messages or diffs. During initial development, the implementation agent must not read new tests. If subagents are unavailable, report BLOCKED; do not claim independent authorship.

## 5. Require independent outputs

**Test agent:** write deterministic, independent, bounded NUnit tests compatible with Unity Test Runner and CLI; use `UnityTest` for yielding. Derive expectations from requirements/contracts, covering applicable normal, boundary, invalid-input, failure, state, lifecycle and cancellation cases. Map acceptance IDs to test names, script paths, intended modes and actual runner routes. Use a factory such as `CreateInstance()` returning the designed type; stub only unavailable construction/wiring with `throw new NotImplementedException()`. Double external dependencies, not the feature under test.

**Implementation agent:** implement agreed behavior using project conventions and frozen signatures/contracts. If a contract change is needed, stop affected work and report the reason to the coordinator; never change it unilaterally.

## 6. Integrate

After both author handoffs are recorded, review tests against requirements before assessing implementation. Replace factory placeholders with the real implementation/dependencies, using Unity object construction where required. Change wiring only; preserve expected results.

Remove accidental duplicate scripts/types/fixtures, temporary copies and unfinished feature/factory stubs. Retain intentional abstract declarations and distinct mode-specific fixtures.

## 7. Verify

1. Compile changed assemblies; run all required feature tests and relevant existing regressions.
2. Verify Test Runner discovery. Retain reproducible CLI commands with installed Unity executable, project path, supported mode/filter arguments, XML results and logs. Use `-runTests -testPlatform EditMode` for Editor-discovered transition tests; also run the supported PlayMode route when using native PlayMode discovery.
3. Confirm expected test identities/counts, actual modes, status and completion; exit code alone is insufficient. No pass if Unity is unavailable, compilation/discovery fails, results are missing, no required tests run, or required tests are skipped/inconclusive.
4. Review every acceptance criterion and perform applicable runtime/integration/build checks; tests are the minimum gate.

All required checks pass: proceed to step 10. Otherwise: step 8.

## 8. Classify failures

Apply the first matching branch:

| Cause | Action |
|---|---|
| Implementation violates spec | Assign implementation repair. |
| Test contradicts spec or misses required behavior | Cite the requirement; assign test repair. |
| Contract needs justified correction | Coordinator updates it and sends the identical revision to both agents. |
| Requirements cannot resolve disagreement | Ask user; mark affected work BLOCKED. |
| Tooling/environment prevents verification | Report BLOCKED with the exact prerequisite. |

Never delete, skip, weaken or change a valid assertion merely to pass.

## 9. Repair within budget

If `repairRound >= 3`, stop with FAILED: unresolved tests/checks, requirement IDs, expected/actual results, logs, attempted repairs and remaining issue.

Otherwise increment once per repair batch. For an AgentStudio ticket, send the Orchestrator the spec, contract, relevant failures and ownership. The Orchestrator assigns each needed repair in sequence. Keep test expectations independent of implementation logic. Contract repairs use the same budget; changing failure category never resets it. This internal Engineering budget is separate from independent-review rejections.

Return to step 6, rerun the complete required feature suite and affected regressions, and repeat applicable acceptance checks.

## 10. Document and deliver

If feature documentation exists, add only unit-test script paths, or a containing folder covering all relevant scripts. Keep results, verification evidence, commands and detailed test mappings out of feature docs; do not create docs solely to list tests.

Confirm one canonical copy per authored script and no unintended duplicate discovery. Report PASSED only after compilation, required tests, acceptance review and applicable integration/runtime checks pass. Include changed files, executed checks, result/log locations and verification limits.
