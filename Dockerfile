FROM python:3.11-slim

RUN apt-get update && apt-get install -y --no-install-recommends \
        curl build-essential g++ && \
    pip install --no-cache-dir \
        "headroom-ai[proxy,memory,code,html]" \
        qdrant-client neo4j mem0ai && \
    apt-get purge -y build-essential g++ && \
    apt-get autoremove -y && \
    rm -rf /var/lib/apt/lists/*

COPY start.py /app/start.py

WORKDIR /data

ENV HEADROOM_HOST=0.0.0.0
ENV HEADROOM_PORT=8787

EXPOSE 8787

HEALTHCHECK --interval=30s --timeout=10s --start-period=30s --retries=3 \
    CMD curl -sf http://localhost:${HEADROOM_PORT}/health || exit 1

ENTRYPOINT ["python", "/app/start.py"]
