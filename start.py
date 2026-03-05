#!/usr/bin/env python3
"""Headroom proxy launcher with full env var configuration.

Maps environment variables to ProxyConfig for features not exposed via CLI
(memory backend selection, Qdrant/Neo4j connection strings, etc.).
"""

import os
import sys


def env_bool(key: str, default: bool = False) -> bool:
    """Read a boolean from environment variable."""
    val = os.environ.get(key, "").strip().lower()
    if not val:
        return default
    return val in ("true", "1", "yes", "on")


def env_int(key: str, default: int) -> int:
    """Read an integer from environment variable."""
    val = os.environ.get(key, "").strip()
    return int(val) if val else default


def env_float(key: str, default: float) -> float:
    """Read a float from environment variable."""
    val = os.environ.get(key, "").strip()
    return float(val) if val else default


def main() -> None:
    from headroom.proxy.server import ProxyConfig, run_server

    config = ProxyConfig(
        # Server
        host=os.environ.get("HEADROOM_HOST", "0.0.0.0"),
        port=env_int("HEADROOM_PORT", 8787),
        openai_api_url=os.environ.get("OPENAI_TARGET_API_URL"),

        # Backend
        backend=os.environ.get("HEADROOM_BACKEND", "anthropic"),

        # Optimization
        optimize=not env_bool("HEADROOM_NO_OPTIMIZE"),
        cache_enabled=not env_bool("HEADROOM_NO_CACHE"),
        rate_limit_enabled=not env_bool("HEADROOM_NO_RATE_LIMIT"),

        # Budget
        budget_limit_usd=env_float("HEADROOM_BUDGET", 0.0) or None,

        # LLMLingua
        llmlingua_enabled=not env_bool("HEADROOM_NO_LLMLINGUA"),
        llmlingua_device=os.environ.get("HEADROOM_LLMLINGUA_DEVICE", "auto"),
        llmlingua_target_rate=env_float("HEADROOM_LLMLINGUA_RATE", 0.3),

        # Code-aware compression
        code_aware_enabled=not env_bool("HEADROOM_NO_CODE_AWARE"),

        # Intelligent context
        intelligent_context=not env_bool("HEADROOM_NO_INTELLIGENT_CONTEXT"),
        intelligent_context_scoring=not env_bool("HEADROOM_NO_INTELLIGENT_SCORING"),

        # Memory system
        memory_enabled=env_bool("HEADROOM_MEMORY", False),
        memory_backend=os.environ.get("HEADROOM_MEMORY_BACKEND", "local"),
        memory_db_path=os.environ.get("HEADROOM_MEMORY_DB_PATH", "/data/headroom_memory.db"),
        memory_inject_tools=not env_bool("HEADROOM_NO_MEMORY_TOOLS"),
        memory_inject_context=not env_bool("HEADROOM_NO_MEMORY_CONTEXT"),
        memory_top_k=env_int("HEADROOM_MEMORY_TOP_K", 10),
        memory_min_similarity=env_float("HEADROOM_MEMORY_MIN_SIMILARITY", 0.3),

        # Qdrant (for qdrant-neo4j backend)
        memory_qdrant_host=os.environ.get("HEADROOM_QDRANT_HOST", "localhost"),
        memory_qdrant_port=env_int("HEADROOM_QDRANT_PORT", 6333),

        # Neo4j (for qdrant-neo4j backend)
        memory_neo4j_uri=os.environ.get("HEADROOM_NEO4J_URI", "neo4j://localhost:7687"),
        memory_neo4j_user=os.environ.get("HEADROOM_NEO4J_USER", "neo4j"),
        memory_neo4j_password=os.environ.get("HEADROOM_NEO4J_PASSWORD", "password"),

        # Logging
        log_file=os.environ.get("HEADROOM_LOG_FILE"),

        # Timeouts
        request_timeout_seconds=env_int("HEADROOM_REQUEST_TIMEOUT", 300),
    )

    # Print startup info
    memory_info = "DISABLED"
    if config.memory_enabled:
        if config.memory_backend == "qdrant-neo4j":
            memory_info = (
                f"qdrant-neo4j "
                f"(qdrant={config.memory_qdrant_host}:{config.memory_qdrant_port}, "
                f"neo4j={config.memory_neo4j_uri})"
            )
        else:
            memory_info = f"local ({config.memory_db_path})"

    print(f"Headroom Proxy starting...", flush=True)
    print(f"  Port:    {config.port}", flush=True)
    print(f"  Backend: {config.backend}", flush=True)
    print(f"  Memory:  {memory_info}", flush=True)

    run_server(config)


if __name__ == "__main__":
    main()
