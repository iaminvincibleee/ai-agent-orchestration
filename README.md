# AI Agent Orchestration

A fully offline, deterministic example of single-agent versus multi-agent orchestration. The agents operate over a tiny local knowledge base so the workflows run without model keys, network access, or side-effecting tools. Replace the agent implementations with model-backed adapters only after adding appropriate permission checks and evaluations.

## Run

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
python -m src.app --mode single --query "What are the trade-offs of multi-agent systems?"
python -m src.app --mode multi --query "What are the trade-offs of multi-agent systems?" --environment dev
pytest
```

The single-agent path retrieves and composes an answer in one step. The multi-agent path hands retrieved evidence to an analyst and then a reviewer; both return source identifiers and abstain when no relevant note is found.

## Environments and Docker

`config/environments/{dev,sit,uat,prod}.yaml` contains non-secret runtime settings. Build with `docker build -t ai-agent-orchestration .`, then run `docker run --rm ai-agent-orchestration --mode multi --query 'What is orchestration?'`.

## Safety and design

This intentionally uses local read-only data and no external tools. Bound agent handoffs, validate tool inputs, use least privilege, add timeouts, and require human approval before consequential actions. Multi-agent complexity should be justified by measured improvements in quality, latency, or cost.
