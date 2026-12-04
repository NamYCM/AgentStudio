# SubmitReview

Record an independent review verdict and evidence.

```powershell
python -B "<studio-root>/Tools/AllWorker/submit_review.py" --document-root "<document-root>" --input "<input-json-path>"
```

- `--document-root`: [DocumentRoot](../CommonParameters/DocumentRoot.md).
- `--input`: UTF-8 JSON file path; alternatively pipe one JSON object on stdin (UTF-8); matching scalar flags `--request-id`, `--assignment-id` may supply IDs. Use actual values; do not read Python source.

**Parameters:** requestId; assignmentId; verdict (PASS, REJECT or UNVERIFIED); findings (criterion-by-criterion results); evidence (array); candidateRevision (actual reviewed revision).

**Result:** Returns notification and recordPath. REJECT counts one independent failure; third rejection pauses ticket. UNVERIFIED does not spend a review attempt.

**If:** Exit 0 / `status: ok`
- Step 1: Treat the tool call as successful.

**Else:**
- Step 1: Reconcile review state, ticket and notifications before retrying; do not count a rejection twice.
