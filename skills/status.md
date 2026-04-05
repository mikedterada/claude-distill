---
name: distill:status
description: Show current memory stats — entry counts by category, last run time, unprocessed sessions
---

Show the current state of distilled memory.

Steps:
1. Run `python ${CLAUDE_PLUGIN_ROOT}/src/distill.py status`
2. Display:
   - Last distillation run timestamp
   - Number of unprocessed sessions pending
   - Memory entry counts by category
   - Top 5 highest-scored entries
