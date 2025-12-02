FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY task1.py .
COPY test_task1.py .

ENTRYPOINT ["python", "task1.py"]