from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "Core"))
from cli import main

if __name__ == "__main__":
    raise SystemExit(main("get_spawn_sub_agent_message"))
