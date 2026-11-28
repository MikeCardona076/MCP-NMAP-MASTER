FROM python:3.11-slim

RUN apt-get update && apt-get install -y nmap

WORKDIR /app

COPY requierements.txt .

RUN pip install --no-cache-dir -r requierements.txt

COPY server.py .

CMD ["python3", "server.py"]


