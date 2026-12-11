# Worker communication

- Step 1: Run [Get Assignment](../../Tools/AllWorker/GetAssignment.md) before performing role work to obtain the task and applicable request or ticket inputs. Read only applicable sources. Record paths actually read in the checkpoint or result. Missing or conflicting required rules block affected work.
- Step 2: At meaningful saved boundaries during the assignment, run [Save Checkpoint](../../Tools/AllWorker/SaveCheckpoint.md); do not spend separate turns on routine progress.
- Step 3: Handle interruptions when applicable.

  **If:** A blocker/decision forces a pause
  - Step 1: Run [Report Blocker](../../Tools/AllWorker/ReportBlocker.md) or [Create Message](../../Tools/AllWorker/CreateMessage.md) with meaningful content and evidence.

    **If:** Role change
    - Use [Request Assignment Change](../../Tools/AllWorker/RequestAssignmentChange.md).
  - Step 2: Pause only dependent work.
  - Step 3: When a reply arrives run [Get Message](../../Tools/AllRole/GetMessage.md).
- Step 4: On completion, submit only if needed.

  **If:** The selected procedure already submitted the result or plan
  - Do not submit it again.

  **Else if:** Retrieved assignment has review: true
  - Run [Submit Review](../../Tools/AllWorker/SubmitReview.md).

  **Else:**
  - Run [Submit Result](../../Tools/AllWorker/SubmitResult.md).

  Do not reproduce detailed records in chat.
