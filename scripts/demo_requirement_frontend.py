"""Local predicate/role hints demo. Does not import AgentRuntime or contact an LLM."""
import argparse
import json
import os
from pathlib import Path
import sys
import socket

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from agree_autogen.requirement_frontend import analyze_requirement, DEFAULT_MODEL


def main():
    def no_network(*args, **kwargs):
        raise RuntimeError("This local demo forbids network connections")
    socket.socket.connect = no_network
    socket.create_connection = no_network
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--examples", type=Path, default=ROOT / "tests/fixtures/frontend_examples.json")
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--model", default=os.environ.get("AGREE_REQUIREMENT_FRONTEND_MODEL", str(ROOT / DEFAULT_MODEL)))
    args = parser.parse_args()
    examples = json.loads(args.examples.read_text(encoding="utf-8"))
    results = [{"id": e["id"], "text": e["text"],
                "result": analyze_requirement(e["text"], args.model,
                    visible_value_names=e.get("visible_value_names", []))} for e in examples]
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(results, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"output": str(args.output.resolve()),
                      "candidates": {r["id"]: len(r["result"]["candidates"]) for r in results}}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
