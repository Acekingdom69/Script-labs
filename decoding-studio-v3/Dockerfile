FROM python:3.12-slim
WORKDIR /app
COPY server.py index.html ./
RUN useradd -m ace
USER ace
EXPOSE 8080
CMD ["python", "server.py"]
