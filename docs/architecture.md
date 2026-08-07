# Architecture

A single LangGraph node wraps one Claude call. Retrieval runs before the model,
never after, so every answer is grounded in the context assembled up front.

- `src/graph.py` — graph definition and entry point
- `src/agent.py` — the model call
- `tools/` — retrieval and account lookup
- `prompts/system.md` — the system prompt, versioned with the code
