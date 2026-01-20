#!/bin/bash

# Vigil360: End-to-End Prototype Orchestrator

echo "🚀 Launching Vigil360 System..."

# 1. Clear old state
rm -rf data/*.jsonl
mkdir -p data

# 2. Start Components in the background
echo "📡 Starting Transaction Simulator..."
python3 simulator/transaction_streamer.py > /dev/null 2>&1 &
SIM_PID=$!

echo "🧠 Starting Vigil Risk Engine..."
python3 engine/vigil_engine.py > /dev/null 2>&1 &
ENG_PID=$!

echo "🕵️ Starting Agentic Enrichment Service..."
python3 agents/mock_enrichment_service.py > /dev/null 2>&1 &
AGENT_PID=$!

echo "📊 Launching Compliance Dashboard..."
# Streamlit usually runs on port 8501
streamlit run dashboard/app.py --server.port 8501 --server.headless true &
DASH_PID=$!

echo "---"
echo "Project Vigil360 is running."
echo "Simulator PID: $SIM_PID"
echo "Engine PID: $ENG_PID"
echo "Agent PID: $AGENT_PID"
echo "Dashboard PID: $DASH_PID"
echo "---"
echo "Access the Dashboard at: http://localhost:8501"
echo "To stop the system, press [CTRL+C] or run 'kill $SIM_PID $ENG_PID $AGENT_PID $DASH_PID'"

# Handle exit
trap "kill $SIM_PID $ENG_PID $AGENT_PID $DASH_PID; echo 'Vigil360 Stopped.'; exit" INT TERM
wait
