#!/bin/bash
echo "Starting FastAPI server locally on port 8000..."

# Navigate to API directory and start the server using poetry
cd api
poetry run uvicorn main:app --reload --host 127.0.0.1 --port 8000