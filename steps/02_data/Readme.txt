STEP 02 - ENTERPRISE DATA
Course link: Data readiness, SQL and unstructured documents.

WHAT ARE WE DOING?
Create synthetic order and shipment tables, plus plain-text policies. Structured data belongs in SQLite; policy prose belongs in document files.

WHY?
The LLM cannot know a particular order's status from general training data. The database is the source of truth.

HOW?
Inspect retailops/db.py and data/policies/*.txt. Initialize from the project root:
  python -m retailops.db
Then inspect the database:
  sqlite3 data/retailops.sqlite3 '.tables'
  sqlite3 data/retailops.sqlite3 'SELECT order_id, status FROM orders;'
If the sqlite3 shell is missing, use Python's built-in sqlite3 module.
Records are fictional, and the dates are deliberately fixed fixtures.

WHAT WE ACCOMPLISH
Five synthetic orders, four tracking records, eight public policy chunks and one staff-only chunk. The database can be rebuilt locally.

CHECKPOINT
ORD-1024 belongs to C001, ORD-1026 belongs to C002. Keep this ownership relationship in mind.
Next: expose these records through authorized integration functions.
