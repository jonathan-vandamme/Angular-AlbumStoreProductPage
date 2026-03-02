FROM python:3.11-slim
WORKDIR /app
COPY apps/agent/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY apps/agent/src ./src
CMD ["uvicorn", "src.main:app", "--host", "0.0.0.0", "--port", "8001"]
