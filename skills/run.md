---
name: distill:run
description: Manually trigger a distillation pass over unprocessed session transcripts
---

Run a manual distillation pass. This mines unprocessed session transcripts, extracts insights, and merges them into memory.

Steps:
1. Run `python ${CLAUDE_PLUGIN_ROOT}/src/distill.py run --verbose`
2. Report how many sessions were processed and a summary of what was learned
3. Show the current memory category counts after the run
