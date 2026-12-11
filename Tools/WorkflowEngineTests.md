# Workflow engine verification

- Run from the Studio root using Python 3.10+:

```powershell
python -B -m unittest discover -s Tools/Tests -p "test_*.py" -v
python -B -m unittest discover -s Tools/Orchestration -p "test_*.py" -v
```

**If:** Relocation verification
- Step 1: Run the documented preview; review inferred usage.
- Step 2: Verify a second preview after approved changes.

**If:** Live integration verification
- Use a disposable project with real configured native controls: initial setup, PM approval, delivery, question/reply, independent review, wake/yield, recovery and merge. Verify actual host spawn and wake behavior.
