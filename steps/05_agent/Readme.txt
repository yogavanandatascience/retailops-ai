STEP 05 - AI AGENT AND CONTROLLED TOOL CALLING
Course link: Agents, structured output, function calling, harness engineering.

WHAT ARE WE DOING?
Connect the retrieval and integration tools through one bounded agent. The model proposes structured tool names and selects evidence IDs. Python runs the allowed functions and constructs an answer from real records and approved excerpts.

WHY?
Text generation alone cannot verify orders. The agent needs software capabilities, but its decisions must be constrained.

HOW?
Read retailops/agent.py, tools.py, ollama_client.py.
1. Screen input and extract a literal order ID.
2. Generate a structured plan in Ollama mode; demo mode uses predictable Python rules.
3. Validate the proposed tool names. Never take arbitrary model-generated SQL or identity.
4. Call permitted tools in fixed order, up to three.
5. Select policy evidence. Return extractive, source-grounded text and trace.
6. Escalate missing evidence and refund requests.
This implements structured model-assisted orchestration, not a general autonomous loop or an MCP server. The model does not produce arbitrary free-form final answers.

CHECKPOINT
  python -c "from retailops.db import initialize; from retailops.agent import answer; from retailops.security import authenticate; initialize(); print(answer('Where is ORD-1024 and can I return it?',authenticate('demo-alex')))"
Confirm order and policy sources are present. To use the model, pass mode='ollama' to answer.

WHAT WE ACCOMPLISH
An auditable, tool-using support assistant that works offline in demo mode even when Ollama is not present.
Next: expose the system through a user interface.
