#!/usr/bin/env bash
set -e
cd "$(dirname "$0")"
if [[ -d .venv ]]; then source .venv/bin/activate; fi
export RETAILOPS_MODE="${RETAILOPS_MODE:-demo}"
python -m uvicorn retailops.api:app --host 127.0.0.1 --port "${PORT:-8000}"
