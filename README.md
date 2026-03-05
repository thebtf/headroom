# Headroom Docker Image

Docker wrapper for [headroom-ai](https://github.com/chopratejas/headroom) — the context optimization layer for LLM applications.

Adds env-var configuration for features not exposed via CLI (memory backend selection, Qdrant/Neo4j connections).

## Quick Start

```bash
docker run -d \
  -p 8787:8787 \
  -e ANTHROPIC_API_KEY=sk-ant-... \
  -v headroom_data:/data \
  -v headroom_cache:/root/.cache \
  thebtf/headroom:latest
```

## Environment Variables

### Core

| Variable | Default | Description |
|----------|---------|-------------|
| `HEADROOM_PORT` | `8787` | Proxy port |
| `HEADROOM_BACKEND` | `anthropic` | API backend (anthropic, bedrock, openrouter, litellm-*) |
| `ANTHROPIC_API_KEY` | — | Anthropic API key |
| `OPENAI_API_KEY` | — | OpenAI API key (for embeddings / OpenAI backend) |

### Memory

| Variable | Default | Description |
|----------|---------|-------------|
| `HEADROOM_MEMORY` | `false` | Enable persistent memory |
| `HEADROOM_MEMORY_BACKEND` | `local` | Backend: `local` (SQLite) or `qdrant-neo4j` |
| `HEADROOM_MEMORY_DB_PATH` | `/data/headroom_memory.db` | SQLite DB path (local backend) |
| `HEADROOM_QDRANT_HOST` | `localhost` | Qdrant host |
| `HEADROOM_QDRANT_PORT` | `6333` | Qdrant REST port |
| `HEADROOM_NEO4J_URI` | `neo4j://localhost:7687` | Neo4j Bolt URI |
| `HEADROOM_NEO4J_USER` | `neo4j` | Neo4j username |
| `HEADROOM_NEO4J_PASSWORD` | `password` | Neo4j password |
| `HEADROOM_MEMORY_TOP_K` | `10` | Memories to inject per request |

### Compression

| Variable | Default | Description |
|----------|---------|-------------|
| `HEADROOM_NO_LLMLINGUA` | `false` | Disable ML-based compression |
| `HEADROOM_LLMLINGUA_DEVICE` | `auto` | LLMLingua device (auto/cuda/cpu) |
| `HEADROOM_NO_CODE_AWARE` | `false` | Disable AST-based code compression |
| `HEADROOM_BUDGET` | — | Daily budget limit in USD |

## Usage

```bash
# With Claude Code
ANTHROPIC_BASE_URL=http://unleashed.lan:8787 claude

# With Cursor / OpenAI-compatible
OPENAI_BASE_URL=http://unleashed.lan:8787/v1 cursor
```
