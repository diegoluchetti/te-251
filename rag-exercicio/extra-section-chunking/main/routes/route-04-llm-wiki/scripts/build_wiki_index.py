"""Build graph JSON and CSV indexes from generated Route 4 wiki Markdown trees."""

from __future__ import annotations

import argparse
import csv
import json
import re
from pathlib import Path
from typing import Any


def repo_root_from_script() -> Path:
    return Path(__file__).resolve().parents[5]


def route04_wiki_default() -> Path:
    return Path(__file__).resolve().parents[1] / "data" / "wiki"


def find_md_links(body: str) -> list[tuple[str, str]]:
    """Return list of (label, relative_path) from markdown links."""
    out: list[tuple[str, str]] = []
    for m in re.finditer(r"\[([^\]]*)\]\(([^)]+)\)", body):
        out.append((m.group(1).strip(), m.group(2).strip()))
    return out


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--wiki-root", type=Path, default=route04_wiki_default())
    parser.add_argument(
        "--out-graph",
        type=Path,
        default=None,
        help="Directory for nodes.json and edges.json (default: wiki-root/graph)",
    )
    args = parser.parse_args()
    wiki = args.wiki_root
    graph_dir = args.out_graph or (wiki / "graph")
    graph_dir.mkdir(parents=True, exist_ok=True)
    idx_dir = wiki / "indexes"
    idx_dir.mkdir(parents=True, exist_ok=True)

    nodes: list[dict[str, Any]] = []
    edges: list[dict[str, str]] = []

    for sub in ("sections", "subparts", "concepts"):
        d = wiki / sub
        if not d.is_dir():
            continue
        for md in sorted(d.glob("*.md")):
            rel = md.relative_to(wiki).as_posix()
            text = md.read_text(encoding="utf-8", errors="replace")
            title = ""
            for line in text.splitlines():
                if line.startswith("# "):
                    title = line[2:].strip()
                    break
            nodes.append(
                {
                    "id": rel,
                    "kind": sub.rstrip("s"),
                    "path": rel,
                    "title": title,
                    "chars": len(text),
                }
            )
            base = md.parent
            for _lbl, href in find_md_links(text):
                if href.startswith("http"):
                    continue
                target = (base / href).resolve()
                try:
                    trel = target.relative_to(wiki.resolve()).as_posix()
                    edges.append({"source": rel, "target": trel, "kind": "markdown_link"})
                except ValueError:
                    pass

    (graph_dir / "nodes.json").write_text(
        json.dumps(nodes, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    (graph_dir / "edges.json").write_text(
        json.dumps(edges, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )

    with (idx_dir / "section_index.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["wiki_path", "title", "chars"])
        for n in nodes:
            if n["kind"] == "section":
                w.writerow([n["path"], n["title"], n["chars"]])

    with (idx_dir / "all_pages_index.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["wiki_path", "kind", "title", "chars"])
        for n in nodes:
            w.writerow([n["path"], n["kind"], n["title"], n["chars"]])

    print(f"Wrote {graph_dir}/nodes.json ({len(nodes)} nodes), edges.json ({len(edges)} edges)")
    print(f"Wrote {idx_dir}/section_index.csv and all_pages_index.csv")


if __name__ == "__main__":
    main()
