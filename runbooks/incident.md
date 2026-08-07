# Runbook: agent returning ungrounded answers

1. Check retrieval returned non-empty context (`tools/search.py`).
2. Confirm `prompts/system.md` is the deployed revision.
3. If retrieval is empty and the model answered anyway, treat as a grounding
   failure and disable the node via `make serve --safe-mode`.
