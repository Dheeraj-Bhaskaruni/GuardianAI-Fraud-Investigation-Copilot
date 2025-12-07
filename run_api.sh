#!/bin/bash
# Activate virtual environment
source venv/bin/activate

# Navigate to project root
cd guardian_ai

# Add parent dir to python path to allow imports
export PYTHONPATH=$PYTHONPATH:$(pwd)/..

# Load environment variables from .env if it exists
if [ -f .env ]; then
  export $(grep -v '^#' .env | xargs)
fi

# Run API
echo "Starting GuardianAI API..."
uvicorn src.inference_service:app --host 0.0.0.0 --port 8000 --reload
