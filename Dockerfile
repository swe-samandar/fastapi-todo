# --- Step 1: Base image ---
FROM python:3.12-slim

# --- Step 2: Workdir ---
WORKDIR /app

# --- Step 3: Dependencies ---
COPY . .
RUN pip install --no-cache-dir -r requirements.txt

# --- Step 5: Expose port ---
EXPOSE 8000

# --- Step 6: Run the app ---
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]

