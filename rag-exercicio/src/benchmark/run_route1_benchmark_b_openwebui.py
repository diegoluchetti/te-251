"""Re-fill Route~1 Benchmark B rows via Open WebUI RAG (Knowledge collection).

Requires Open WebUI running and an API key. Set:

- ``OPEN_WEBUI_BASE_URL`` (default ``http://127.0.0.1:3000``)
- ``OPEN_WEBUI_API_KEY`` — Settings → Account → API key
- ``OPEN_WEBUI_KNOWLEDGE_COLLECTION_ID`` — UUID of the Knowledge collection (e.g. ``TE-251``)
- ``OPEN_WEBUI_RAG_TOP_K`` (optional) — ``k`` for retrieval evidence (default ``5``); align with the
  server's RAG TOP_K when possible.

Optional: env files loaded in order:

1. ``extra-section-chunking/main/routes/route-01-openwebui-baseline/.env`` (**overrides** existing shell
   values for ``OPEN_WEBUI_*`` and common API-key typos so a stale system env does not mask this file)
2. ``raw/benchmark_outputs/.env.openwebui`` (fills only keys not already set)

``OPENWEBI_API_KEY`` (typo) is mapped to ``OPEN_WEBUI_API_KEY`` if the latter is unset/blank after loads.

**RAG evidence for papers:** Stateless ``POST /api/chat/completions`` often omits ``sources`` in the JSON
body (Open WebUI merges ``events`` into dict responses for persisted chats, but not always for API-only
calls). This script therefore calls ``POST /api/v1/retrieval/query/collection`` with
``collection_names: [<knowledge UUID>]`` — the same convention as ``get_sources_from_items`` for
``type: collection`` — to record top-``k`` chunk text and vector distances as **reproducible** evidence.
Optional fields per row: ``route1_retrieval_evidence`` (``query_collection``, ``chat_completion``,
``both``, ``none``), ``route1_query_collection_error`` on failure.

Each pending row (``status == pending_route1_rerun``) is sent as ``POST /api/chat/completions`` with
``files: [{{"type": "collection", "id": ...}}]``.

Usage::

    python src/benchmark/run_route1_benchmark_b_openwebui.py --dry-run
    python src/benchmark/run_route1_benchmark_b_openwebui.py
    python src/benchmark/run_route1_benchmark_b_openwebui.py --retrieval-evidence-only
"""

from __future__ import annotations

import argparse
import json
import os
import ssl
import time
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any


def repo_root() -> Path:
    return Path(__file__).resolve().parents[2]


_OPENWEBUI_ENV_KEYS = frozenset(
    {
        "OPEN_WEBUI_BASE_URL",
        "OPEN_WEBUI_API_KEY",
        "OPEN_WEBUI_KNOWLEDGE_COLLECTION_ID",
        "OPEN_WEBUI_RAG_TOP_K",
        "OPENWEBI_API_KEY",
        "OPENWEBUI_API_KEY",
    }
)


def load_env_file(path: Path, *, override: bool = False) -> None:
    """Set os.environ from KEY=value lines.

    If ``override`` is False (default), never overwrites existing variables.
    If True, overwrites only keys listed in ``_OPENWEBUI_ENV_KEYS`` (route-01 ``.env`` wins).
    """
    if not path.is_file():
        return
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, _, val = line.partition("=")
        key = key.strip()
        val = val.strip().strip("'").strip('"')
        if not key:
            continue
        if override and key not in _OPENWEBUI_ENV_KEYS:
            continue
        if override or key not in os.environ:
            os.environ[key] = val


def http_json(
    url: str,
    method: str,
    payload: dict[str, Any] | None,
    headers: dict[str, str],
    *,
    timeout: float = 300.0,
) -> Any:
    data = None if payload is None else json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    ctx = ssl.create_default_context()
    try:
        with urllib.request.urlopen(req, timeout=timeout, context=ctx) as resp:
            body = resp.read().decode("utf-8")
            return json.loads(body) if body else None
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"HTTP {exc.code}: {detail[:1200]}") from exc


def _normalize_doc_chunk(chunk: Any) -> str | None:
    if isinstance(chunk, str) and chunk.strip():
        return chunk.strip()
    if isinstance(chunk, list):
        parts = [str(x).strip() for x in chunk if str(x).strip()]
        if parts:
            return "\n".join(parts)
    return None


def _flatten_sources(obj: Any) -> tuple[str, list[float]]:
    """Return (context_blob, distances) from heterogeneous Open WebUI payloads."""
    texts: list[str] = []
    dists: list[float] = []
    if isinstance(obj, list):
        for i, item in enumerate(obj, start=1):
            if isinstance(item, dict):
                raw_doc = item.get("document")
                chunk = None
                if isinstance(raw_doc, list):
                    chunk = _normalize_doc_chunk(raw_doc)
                elif isinstance(raw_doc, str):
                    chunk = raw_doc.strip() or None
                if chunk is None:
                    chunk = _normalize_doc_chunk(
                        item.get("text") or item.get("content") or None
                    )
                if chunk is None and isinstance(item.get("source"), dict):
                    inner = item["source"].get("content")
                    if isinstance(inner, str):
                        chunk = inner.strip() or None
                if chunk:
                    texts.append(f"[chunk {i}]\n{chunk}")
                d = item.get("distance") or item.get("score")
                if isinstance(d, (int, float)):
                    dists.append(float(d))
            elif isinstance(item, str) and item.strip():
                texts.append(f"[chunk {i}]\n{item.strip()}")
    elif isinstance(obj, dict):
        inner = obj.get("sources") or obj.get("citations") or obj.get("documents")
        if inner is not None:
            return _flatten_sources(inner)
    return "\n\n---\n\n".join(texts), dists


def extract_route1_fields(api_out: dict[str, Any]) -> tuple[str, str, list[str], list[float]]:
    try:
        msg = api_out["choices"][0]["message"]
        content = str(msg.get("content") or "")
    except (KeyError, IndexError, TypeError):
        content = ""
        msg = {}
    ctx = ""
    dists: list[float] = []
    pages: list[str] = []
    for key in ("sources", "citations", "documents", "meta", "metadata"):
        if key in api_out and api_out[key] is not None:
            ctx, dists = _flatten_sources(api_out[key])
            if ctx or dists:
                break
    if not ctx and isinstance(msg, dict):
        ctx, dists = _flatten_sources(msg)
    return content, ctx, pages, dists


def flatten_query_collection_response(body: dict[str, Any]) -> tuple[str, list[float]]:
    """Map Open WebUI ``/api/v1/retrieval/query/collection`` JSON to context + distances."""
    docs = body.get("documents")
    dist_block = body.get("distances")
    if not isinstance(docs, list) or not docs:
        return "", []
    row0 = docs[0] if isinstance(docs[0], list) else docs
    if not isinstance(row0, list):
        return "", []
    dist0: list[Any] = []
    if isinstance(dist_block, list) and dist_block and isinstance(dist_block[0], list):
        dist0 = dist_block[0]
    texts: list[str] = []
    flat_d: list[float] = []
    for i, doc in enumerate(row0, start=1):
        chunk = _normalize_doc_chunk(doc)
        if chunk:
            texts.append(f"[chunk {i}]\n{chunk}")
        if i - 1 < len(dist0):
            d = dist0[i - 1]
            if isinstance(d, (int, float)):
                flat_d.append(float(d))
    return "\n\n---\n\n".join(texts), flat_d


def query_collection_evidence(
    base: str,
    collection_id: str,
    query: str,
    k: int,
    headers: dict[str, str],
    *,
    timeout: float = 120.0,
) -> tuple[str, list[float], str | None]:
    """Return (context_blob, distances, error_message_or_none)."""
    url = f"{base}/api/v1/retrieval/query/collection"
    payload = {"collection_names": [collection_id], "query": query, "k": k}
    try:
        out = http_json(url, "POST", payload, headers, timeout=timeout)
    except RuntimeError as exc:
        return "", [], str(exc)[:800]
    if not isinstance(out, dict):
        return "", [], "unexpected non-object JSON from query/collection"
    ctx, dists = flatten_query_collection_response(out)
    return ctx, dists, None


def retrieval_evidence_tag(chat_ctx: str, chat_dists: list[float], q_ctx: str) -> str:
    c = bool(chat_ctx.strip())
    q = bool(q_ctx.strip())
    if c and q:
        return "both"
    if q:
        return "query_collection"
    if c or bool(chat_dists):
        return "chat_completion"
    return "none"


def normalize_openwebui_env() -> None:
    """Map common typo / alternate names to OPEN_WEBUI_API_KEY."""
    if (os.environ.get("OPEN_WEBUI_API_KEY") or "").strip():
        return
    for alt in ("OPENWEBI_API_KEY", "OPENWEBUI_API_KEY"):
        v = (os.environ.get(alt) or "").strip()
        if v:
            os.environ["OPEN_WEBUI_API_KEY"] = v
            break


def main() -> None:
    root = repo_root()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--benchmark-json",
        type=Path,
        default=root / "raw" / "benchmark_outputs" / "benchmark_b_results.json",
    )
    parser.add_argument("--temperature", type=float, default=0.2)
    parser.add_argument("--top-p", type=float, default=0.9)
    parser.add_argument("--sleep-s", type=float, default=0.5, help="Pause between API calls.")
    parser.add_argument(
        "--http-timeout",
        type=float,
        default=1200.0,
        help="Seconds for each POST /api/chat/completions (B10 can be slow on small models).",
    )
    parser.add_argument(
        "--retrieval-top-k",
        type=int,
        default=None,
        help="Override OPEN_WEBUI_RAG_TOP_K for query/collection evidence (default 5).",
    )
    parser.add_argument(
        "--retrieval-timeout",
        type=float,
        default=120.0,
        help="Seconds for each POST /api/v1/retrieval/query/collection.",
    )
    parser.add_argument(
        "--no-query-collection",
        action="store_true",
        help="Skip retrieval evidence API (chat completions only).",
    )
    parser.add_argument(
        "--retrieval-evidence-only",
        action="store_true",
        help="Only call query/collection for each row with a question; do not run chat completions.",
    )
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    route01_env = (
        root
        / "extra-section-chunking"
        / "main"
        / "routes"
        / "route-01-openwebui-baseline"
        / ".env"
    )
    load_env_file(route01_env, override=True)
    load_env_file(root / "raw" / "benchmark_outputs" / ".env.openwebui")
    normalize_openwebui_env()

    base = os.environ.get("OPEN_WEBUI_BASE_URL", "http://127.0.0.1:3000").rstrip("/")
    token = (os.environ.get("OPEN_WEBUI_API_KEY") or "").strip()
    coll = (os.environ.get("OPEN_WEBUI_KNOWLEDGE_COLLECTION_ID") or "").strip()
    top_k = args.retrieval_top_k
    if top_k is None:
        try:
            top_k = int((os.environ.get("OPEN_WEBUI_RAG_TOP_K") or "5").strip() or "5")
        except ValueError:
            top_k = 5
    if top_k < 1:
        top_k = 1

    if not args.dry_run and (not token or not coll):
        raise SystemExit(
            "Set OPEN_WEBUI_API_KEY and OPEN_WEBUI_KNOWLEDGE_COLLECTION_ID (or use --dry-run)."
        )

    data: list[dict[str, Any]] = json.loads(args.benchmark_json.read_text(encoding="utf-8"))
    headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}
    chat_url = f"{base}/api/chat/completions"

    if args.retrieval_evidence_only:
        n = sum(1 for r in data if str(r.get("question", "")).strip())
        if args.dry_run:
            print(f"Would run query/collection on {n} rows (k={top_k}) via {base}")
            return
        for row in data:
            q = str(row.get("question", "")).strip()
            if not q:
                continue
            q_ctx, q_dists, q_err = ("", [], None)
            if not args.no_query_collection:
                q_ctx, q_dists, q_err = query_collection_evidence(
                    base, coll, q, top_k, headers, timeout=args.retrieval_timeout
                )
            chat_ctx = str(row.get("retrieved_context") or "")
            chat_d = row.get("retrieval_distances") or []
            chat_d_list: list[float] = []
            for x in chat_d:
                try:
                    chat_d_list.append(float(x))
                except (TypeError, ValueError):
                    pass
            if q_ctx.strip():
                row["retrieved_context"] = q_ctx
                row["retrieval_distances"] = q_dists
            row["route1_retrieval_evidence"] = retrieval_evidence_tag(chat_ctx, chat_d_list, q_ctx)
            if q_err:
                row["route1_query_collection_error"] = q_err
            else:
                row.pop("route1_query_collection_error", None)
            row["route1_retrieval_top_k"] = top_k
            pid = row.get("prompt_id", "")
            print(
                f"evidence {pid} tag={row['route1_retrieval_evidence']} "
                f"ctx_chars={len(str(row.get('retrieved_context', '')))}",
                flush=True,
            )
            args.benchmark_json.write_text(
                json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
            )
            time.sleep(args.sleep_s)
        print(f"Wrote {args.benchmark_json}")
        return

    pending = [r for r in data if str(r.get("status", "")).strip() == "pending_route1_rerun"]
    if args.dry_run:
        print(f"Would process {len(pending)} rows via {base}/api/chat/completions")
        return

    for row in pending:
        model = str(row.get("model", "")).strip()
        q = str(row.get("question", "")).strip()
        if not model or not q:
            continue
        payload = {
            "model": model,
            "messages": [{"role": "user", "content": q}],
            "temperature": args.temperature,
            "top_p": args.top_p,
            "stream": False,
            "files": [{"type": "collection", "id": coll}],
        }
        t0 = time.perf_counter()
        out = http_json(chat_url, "POST", payload, headers, timeout=args.http_timeout)
        elapsed = time.perf_counter() - t0
        response, chat_ctx, pages, chat_dists = extract_route1_fields(
            out if isinstance(out, dict) else {}
        )
        q_ctx, q_dists, q_err = ("", [], None)
        if not args.no_query_collection:
            q_ctx, q_dists, q_err = query_collection_evidence(
                base, coll, q, top_k, headers, timeout=args.retrieval_timeout
            )

        if q_ctx.strip():
            row["retrieved_context"] = q_ctx
            row["retrieval_distances"] = q_dists
        elif chat_ctx.strip() or chat_dists:
            row["retrieved_context"] = chat_ctx
            row["retrieval_distances"] = chat_dists
        else:
            row["retrieved_context"] = ""
            row["retrieval_distances"] = []

        row["response"] = response
        row["retrieved_pages"] = pages
        row["latency_seconds"] = round(elapsed, 3)
        row["status"] = "success" if response.strip() else "empty_response"
        row["rag_enabled"] = True
        row["route1_retrieval_evidence"] = retrieval_evidence_tag(
            chat_ctx, chat_dists, q_ctx
        )
        row["route1_retrieval_top_k"] = top_k
        if q_err:
            row["route1_query_collection_error"] = q_err
        else:
            row.pop("route1_query_collection_error", None)

        pid = row.get("prompt_id", "")
        print(
            f"OK {model} {pid} latency_s={elapsed:.2f} "
            f"ctx_chars={len(str(row.get('retrieved_context', '')))} "
            f"evidence={row['route1_retrieval_evidence']}",
            flush=True,
        )
        args.benchmark_json.write_text(
            json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )
        time.sleep(args.sleep_s)

    print(f"Wrote {args.benchmark_json}")


if __name__ == "__main__":
    main()
