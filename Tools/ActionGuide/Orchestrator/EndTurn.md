# END_TURN

- Write a brief final status and end the current assistant turn immediately, even if the Studio request is still running. Do not call wait_agent, poll, sleep, or make any other tool call as a replace method, just stop.
- Do this even if the current task is not completed, because another workflow event will wake you later to continue. Trust this.
