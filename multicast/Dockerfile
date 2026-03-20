FROM python:3.11-slim
RUN apt-get update && apt-get install -y tcpdump && rm -rf /var/lib/apt/lists/*
WORKDIR /app
COPY multicast_receiver.py .
CMD ["python", "multicast_receiver.py"]
