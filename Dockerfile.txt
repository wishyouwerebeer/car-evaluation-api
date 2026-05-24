FROM python:3.10-slim

WORKDIR /app

# Install Poetry globally
RUN pip install --no-cache-dir poetry==1.8.3

# Copy the entire project context
COPY . .

# Move into the api directory to set up the virtual environment and install dependencies
WORKDIR /app/api
RUN poetry config virtualenvs.in-project true \
    && poetry install --only main --no-root

# Update PATH to use the virtual environment binaries strictly
ENV PATH="/app/api/.venv/bin:$PATH"

# Move back to root directory for execution
WORKDIR /app

EXPOSE 8080

CMD ["uvicorn", "api.main:app", "--host", "0.0.0.0", "--port", "8080"]