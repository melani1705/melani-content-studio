import argparse
import json
from pathlib import Path
from .planner import PlanError, build_plan

def main():
    parser = argparse.ArgumentParser(description="Melani Content Studio — local planning")
    commands = parser.add_subparsers(dest="command", required=True)
    command = commands.add_parser("plan")
    command.add_argument("input", type=Path)
    command.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    try:
        source = json.loads(args.input.read_text(encoding="utf-8"))
        plan = build_plan(source)
        args.out.mkdir(parents=True, exist_ok=True)
        target = args.out / "plan.json"
        target.write_text(json.dumps(plan, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    except (OSError, ValueError, TypeError, PlanError) as exc:
        parser.error(str(exc))
    print(f"Planned only; no render or publication: {target}")

if __name__ == "__main__":
    main()
