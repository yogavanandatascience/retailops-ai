STEP 07 - SECURITY, EVALUATION AND OBSERVABILITY
Course link: Guardrails, golden datasets, eval gates, trajectory checks.

WHAT ARE WE DOING?
Evaluate the assistant on normal, ambiguous and adversarial inputs. Show how customer authorization, allowlisted tools and source filtering constrain behavior.

WHY?
A successful demonstration is not proof of reliability. We need repeatable test evidence.

HOW?
  python -m unittest discover -s tests -v
  python -m retailops.evaluate --mode demo
Read data/golden_cases.json (expected outcomes), tests/test_retailops.py (regression tests) and reports/evaluation_demo.json (measured results).
For the real model, run with Ollama active:
  python -m retailops.evaluate --mode ollama
The command returns a non-zero exit code if a case fails; this is the basic evaluation gate.
Use the browser trace to identify tool calls and timing. reports/execution_log.jsonl contains only execution metadata, without raw customer messages, tokens, or order records.

CHECKPOINT
Try cross-customer order access, missing order IDs, refund requests and an injection-like input. Review status, sources and trace.
Tests are synthetic and small; they do not establish production accuracy. The input filter is illustrative, not a robust injection detector. The real model must be evaluated on your machine.

WHAT WE ACCOMPLISH
Repeatable unit/integration tests, a golden-set regression score, a minimal eval gate and basic observability.
Next: document and transfer the application.
