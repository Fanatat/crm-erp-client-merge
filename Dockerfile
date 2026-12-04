FROM python:3.12-slim
WORKDIR /app
COPY merge.py demo_records.json test_merge.py ./
USER 65534:65534
CMD ["python", "-B", "merge.py", "--demo"]
