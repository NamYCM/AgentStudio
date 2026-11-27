# Replies to existing workers

Send answers directly to the assigned PM or other worker using native existing-agent messaging or follow-up. Skip the planner and spawn-slot checks for replies. On delivery failure, reconcile worker and message state before retrying. After delivery, handle any independent actionable events and schedule newly eligible work if needed. Otherwise continue the interrupted delivery step or batch. If woken only to reply, immediately yield again (resume the native wait in bounded mode).
