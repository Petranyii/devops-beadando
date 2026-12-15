FROM python:3.12-slim
WORKDIR /app
COPY app.py index.html test_app.py ./
USER 10001
EXPOSE 8000
CMD ["python", "app.py"]
