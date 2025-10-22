
FROM python:3.10-slim
WORKDIR /app
COPY . .
RUN pip install -U pip && pip install -e .
EXPOSE 8000
CMD ["uvicorn", "enterprise_agents.api.app:app", "--host", "0.0.0.0", "--port", "8000"]
