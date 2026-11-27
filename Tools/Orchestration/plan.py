"""Read a snapshot from a UTF-8 JSON file or stdin and print a dispatch plan."""
import json
import sys
from pathlib import Path

from dispatch_plan import plan_dispatch


def main():
    try:
        if len(sys.argv) > 2:
            raise ValueError("Usage: python plan.py [snapshot.json] (or JSON on stdin)")
        raw = Path(sys.argv[1]).read_bytes() if len(sys.argv) == 2 else sys.stdin.buffer.read()
        snapshot = json.loads(raw.decode("utf-8-sig"))
        print(json.dumps(plan_dispatch(snapshot), ensure_ascii=True, separators=(",", ":")))
        return 0
    except (OSError, ValueError) as error:
        print(f"AgentStudio dispatch planner: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
