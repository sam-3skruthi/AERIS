#!/usr/bin/env bash
# Start the AERIS stack: FastAPI (default :8000) + Streamlit UI (default :8501).
#   MISSIONSTATE_INTERPRETER=rules|ollama|auto   (default rules)
#   MISSIONSTATE_DB=var/sessions.sqlite3         (SQLite file; created automatically)
#   MISSIONSTATE_API_PORT / MISSIONSTATE_UI_PORT to change ports.
# Stop with Ctrl-C (both processes are stopped).
set -euo pipefail
cd "$(dirname "$0")/.."
export MISSIONSTATE_INTERPRETER="${MISSIONSTATE_INTERPRETER:-rules}"
API_PORT="${MISSIONSTATE_API_PORT:-8000}"
UI_PORT="${MISSIONSTATE_UI_PORT:-8501}"
export MISSIONSTATE_API="http://127.0.0.1:${API_PORT}"
PY=".venv/bin/python"
$PY -m uvicorn missionstate.api.app:create_app --factory --port "$API_PORT" &
API_PID=$!
trap 'kill $API_PID 2>/dev/null' EXIT
sleep 2
$PY -m streamlit run src/missionstate/ui/streamlit_app.py --server.port "$UI_PORT"
