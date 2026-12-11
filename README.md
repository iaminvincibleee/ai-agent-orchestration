# AI Agent Orchestration

A portfolio exploring when to use a single agent, when to use multiple agents, and when a deterministic workflow is the better choice.

## Project showcase

- **Single-agent tool use** — a focused assistant that calls a small set of tools, validates inputs, and returns sourced results.
- **Multi-agent handoffs** — divide a bounded task into specialist roles, define handoff criteria, and combine results with a reviewer step.
- **Workflow comparison** — compare a single agent, a multi-agent design, and a conventional pipeline on task success, latency, cost, and failure modes.

## Design principles

Keep permissions least-privileged, constrain tools to the task, preserve human approval for consequential actions, and add timeouts and traceable logs. Multi-agent systems are not automatically more capable; measure whether orchestration improves outcomes before adding complexity. Examples should use mock or read-only tools by default.
