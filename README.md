# RetailOps AI
Enterprise-style customer support and order intelligence — an FDE learning project.

## Start here
Read the numbered `steps/*/Readme.txt` files in order. The source code is shared rather than duplicated in eight copies. Each step points to the exact implementation and checkpoint.

### macOS / Linux
From the extracted project directory:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m retailops.db
python -m unittest discover -s tests -v
python -m retailops.evaluate --mode demo
bash run.sh
```

Open http://127.0.0.1:8000. API documentation is at http://127.0.0.1:8000/docs.

Default mode is **demo** (no Ollama calls). The interface deliberately labels this mode. Demo credentials are openly known; do not publish this service.

### Actual local model mode
In another terminal check `ollama list`; start Ollama if needed. If missing, pull `qwen3:8b` and `nomic-embed-text`. Then stop the demo server and run:

```bash
RETAILOPS_MODE=ollama bash run.sh
```

In another activated terminal:

```bash
python -m retailops.evaluate --mode ollama
```

Ollama mode uses local embeddings and model-generated structured tool plans/evidence selection. It renders answers from approved excerpts and database records, not free-form model prose. The local model integration was implemented, but must be tested with real installed models on your Mac. Explicit keyword/deterministic fallback handles unavailable models.

### Try the API
```bash
curl -X POST http://127.0.0.1:8000/api/chat \
  -H 'Content-Type: application/json' \
  -H 'Authorization: Bearer demo-alex' \
  -d '{"message":"Where is ORD-1024 and can I return it?"}'
```

## What to study
| Step | Readme | Implementation |
|---|---|---|
| 01 | Discovery | docs/Project_Scope.txt |
| 02 | Data | retailops/db.py, data/policies |
| 03 | Integration | retailops/security.py, tools.py, api.py |
| 04 | Retrieval | retailops/retrieval.py, ollama_client.py |
| 05 | Agent | retailops/agent.py |
| 06 | UI | web/ and retailops/api.py |
| 07 | Security and evaluation | tests/, retailops/evaluate.py, data/golden_cases.json |
| 08 | Handoff | docs/Runbook.txt, reports/ |

## Demo identities and sample cases
- Alex (demo-alex): ORD-1024, ORD-1025, ORD-1028.
- Maya (demo-maya): ORD-1026, ORD-1027.
- Staff (demo-staff): read-only demo staff access.
- Ask: "Can I return a damaged item?"
- Ask: "Please issue a refund." (Escalation only.)
- Try Alex accessing ORD-1026 (deny).

## Architecture
Browser → FastAPI → validated demo identity/input → structured planner → allowed read-only tools (SQLite / simulated carrier / retrieval) → evidence selection → source-grounded response → trace.

## Scope and limitations
This is a single-machine educational proof of concept, not an enterprise production deployment. There is no live courier, real SSO, real refund processing, MCP server, vector database service, or autonomous multi-agent system. The UI is a dependency-light browser interface rather than Streamlit. Demo retrieval is keyword based; Ollama mode uses semantic + keyword retrieval. Golden datasets and test results use synthetic examples only. Guardrails and demo bearer tokens are classroom controls, not defenses sufficient for a public deployment.
