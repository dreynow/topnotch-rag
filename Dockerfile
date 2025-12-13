FROM python:3.12-slim

WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy app code
COPY rag/ ./rag/
COPY storage_content ./storage_content
COPY storage_typesense ./storage_typesense
COPY main.py .

CMD ["python", "main.py"]
