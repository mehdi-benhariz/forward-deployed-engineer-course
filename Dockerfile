FROM python:3.12-slim
WORKDIR /srv
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY assistant/ assistant/
COPY shop_server.py .
RUN useradd --no-create-home runner
USER runner
ARG VERSION=dev
ENV VERSION=$VERSION PYTHONUNBUFFERED=1
CMD ["uvicorn", "assistant.web:app", "--host", "0.0.0.0", "--port", "8000"]
