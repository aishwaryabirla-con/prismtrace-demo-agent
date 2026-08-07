# prismtrace-demo-agent

A deliberately small LangGraph + Claude agent used to exercise PRISMtrace's
GitHub App connection and shallow repository discovery.

It is shaped to hit every branch of the discovery path filter: root manifests, a
CI workflow, `prompts/`, `docs/`, `policies/`, `runbooks/`, `tools/`, and
`src/` files whose names carry the agent/model/config/prompt/graph tokens.
