#!/bin/bash
# Activate virtual environment
source venv/bin/activate

# Navigate to project root
cd guardian_ai

# Run Dashboard
echo "Starting GuardianAI Dashboard..."
streamlit run src/dashboard.py
