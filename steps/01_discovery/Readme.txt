STEP 01 - DISCOVERY AND SCOPING
Course link: Customer discovery, problem decomposition, SOW, PRD, ADR.

WHAT ARE WE DOING?
We act as a forward deployed engineer for a fictional online retailer. Staff spend time checking order records, tracking information and return policies. We need a narrow, verifiable customer support solution.

WHY?
An FDE must solve a business problem, not merely demonstrate an LLM. We define success BEFORE touching code.

HOW?
Read docs/Project_Scope.txt. The first version handles read-only order lookup, simulated carrier tracking and policy questions. Unknown orders and refunds are escalated; no transactions are executed.

WHAT WE ACCOMPLISH
- A clear target user, use cases and scope.
- Acceptance criteria and honest success measures.
- An architecture decision to use local models and synthetic data.

CHECKPOINT
Explain aloud: why should refunds not be automated in version one?
Next: generate the company's data so the system has a source of truth.
