"""Configuration. All defaults are for local classroom use."""
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
REPORTS = ROOT / "reports"
DB = DATA / "retailops.sqlite3"
POLICIES = DATA / "policies"
MODE = os.getenv("RETAILOPS_MODE", "demo").lower()
OLLAMA_URL = os.getenv("OLLAMA_URL", "http://127.0.0.1:11434").rstrip("/")
CHAT_MODEL = os.getenv("CHAT_MODEL", "qwen3:8b")
EMBED_MODEL = os.getenv("EMBED_MODEL", "nomic-embed-text")
TIMEOUT = float(os.getenv("MODEL_TIMEOUT", "90"))
# Public demo credentials; no real identities or production access.
DEMO_TOKENS = {"demo-alex": ("C001", "customer"), "demo-maya": ("C002", "customer"),
               "demo-staff": ("staff", "staff")}
