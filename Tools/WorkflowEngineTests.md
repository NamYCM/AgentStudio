# Workflow engine verification

- Step 1: Run from the Studio root using Python 3.10+:

```powershell
python -B -m unittest discover -s Tools/Tests -p "test_*.py" -v
python -B -m unittest discover -s Tools/Orchestration -p "test_*.py" -v
```

The first suite exercises a temporary document root with fake native worker IDs; it never invokes an AI or a real project. The second preserves the prior dispatch planner tests. 
**If:** Relocation verification
- Step 1: Run the documented preview; review inferred usage.
- Step 2: Verify a second preview after approved changes.

**If:** Live integration verification
- Step 1: Use a disposable project with real configured native controls: initial setup, PM approval, delivery, question/reply, independent review, wake/yield, recovery and merge. The simulated tests do not verify the host's actual spawn or wake behavior.
