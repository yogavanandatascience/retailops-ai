STEP 03 - ENTERPRISE INTEGRATION
Course link: API integration, SQL, authentication, RBAC.

WHAT ARE WE DOING?
Expose a read-only database interface and simulated courier tool; connect it to an HTTP backend.

WHY?
A model must not generate arbitrary SQL or retrieve another customer's private records.

HOW?
Read retailops/db.py, security.py, tools.py and api.py.
- get_order uses parameterized SQL and customer ownership filters.
- get_tracking repeats the same authorization check.
- The API authenticates a demo bearer token and validates message length.
- The tool dispatcher accepts only get_order, get_tracking and search_policy.
The courier data is a local fixture, not a live carrier API.

CHECKPOINT
From the root:
  python -c "from retailops.db import initialize,get_order; from retailops.security import authenticate; initialize(); print(get_order('ORD-1024',authenticate('demo-alex')))"
Change the order to ORD-1026: the authorized query should return None.

WHAT WE ACCOMPLISH
A repeatable integration boundary that can later wrap real systems.
Next: retrieve policy information from unstructured documents.
