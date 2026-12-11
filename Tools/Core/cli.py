"""Shared CLI for the documented individual entry points."""
import argparse
import json
from pathlib import Path
import sys
from workflow_engine import Engine
from output_projection import agent_output, error_instruction


class AgentArgumentParser(argparse.ArgumentParser):
    def error(self, message):
        raise ValueError(message)


def main(operation):
    parser = AgentArgumentParser(description=operation)
    parser.add_argument("--document-root", required=True)
    parser.add_argument("--request-id")
    parser.add_argument("--ticket-id")
    parser.add_argument("--assignment-id")
    parser.add_argument("--message-id")
    parser.add_argument("--input", help="UTF-8 JSON file; omit for JSON on stdin")
    try:
        args = parser.parse_args()
        raw = Path(args.input).read_text(encoding="utf-8-sig") if args.input else (
            "" if sys.stdin.isatty() else sys.stdin.read())
        data = json.loads(raw) if raw.strip() else {}
        if not isinstance(data, dict):
            raise ValueError("Input must be one JSON object")
        for key, value in (("requestId", args.request_id), ("ticketId", args.ticket_id),
                           ("assignmentId", args.assignment_id), ("messageId", args.message_id)):
            if value is not None:
                if key in data and data[key] != value:
                    raise ValueError("Conflicting input: " + key)
                data[key] = value
        output = Engine(args.document_root).run(operation, data)
        print(json.dumps(agent_output(operation, data, output), ensure_ascii=True, separators=(",", ":")))
        return 0
    except (OSError, ValueError, KeyError, TypeError, StopIteration) as exc:
        print(json.dumps(error_instruction(operation, exc), ensure_ascii=True))
        return 1
