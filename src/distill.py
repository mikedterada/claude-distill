"""
claude-distill: async memory distillation from Claude Code session transcripts

Pipeline:
  1. mine     — find unprocessed .jsonl transcripts
  2. synthesize — extract structured insights via Claude API
  3. fetch    — load current memory.json
  4. score    — rank by category signal strength
  5. merge    — deduplicate, resolve contradictions, drop superseded entries
  6. write    — update memory.json, regenerate context.md for injection
"""

import argparse
import sys


def cmd_run(verbose: bool = False):
    """SessionEnd hook entrypoint — mine and merge unprocessed sessions."""
    # TODO: implement pipeline
    pass


def cmd_inject():
    """SessionStart hook entrypoint — write top-k entries to context.md."""
    # TODO: implement injection
    pass


def cmd_status():
    """Show memory stats."""
    # TODO: implement status
    pass


def main():
    parser = argparse.ArgumentParser(prog="distill")
    sub = parser.add_subparsers(dest="command")

    run_p = sub.add_parser("run", help="Mine and distill unprocessed sessions")
    run_p.add_argument("--verbose", action="store_true")

    sub.add_parser("inject", help="Inject top-k memory entries into context.md")
    sub.add_parser("status", help="Show memory stats")

    args = parser.parse_args()

    if args.command == "run":
        cmd_run(verbose=getattr(args, "verbose", False))
    elif args.command == "inject":
        cmd_inject()
    elif args.command == "status":
        cmd_status()
    else:
        parser.print_help()
        sys.exit(1)


if __name__ == "__main__":
    main()
