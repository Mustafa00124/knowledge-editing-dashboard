"""Read-only access to the Sid's Dataset build documents (the Blueprint page).

Only an explicit allowlist of files under datasets/SidsDataset is served; the
id of a document is never turned into a path without checking it against that
allowlist and that the resolved path stays inside the dataset folder.
"""
from __future__ import annotations

import re
from pathlib import Path

import config

ROOT = config.DATASETS_DIR / "SidsDataset"
INVENTORY = ROOT / "inventory"
_INVENTORY_EXCLUDED = {"PILOT_FINDINGS.md"}
_SAFE = re.compile(r"^[A-Za-z0-9_.-]+\.md$")
# The dataset browser's topic order (frontend lib/sidsDatasetTaxonomy.js TOPICS).
TOPIC_ORDER = ["people", "geography", "history", "literature", "finance", "technology", "biology", "chemistry", "physics", "mathematics"]
TOPIC_LABELS = {"literature": "Literature and arts"}
_NAME = re.compile(r"[A-Za-z][A-Za-z0-9_]*")


def usage() -> dict:
    """{name: [record ids]} for every relation or class named in a current formal encoding
    (owl/formal: the main split and the revamp dev split), for the catalogue pages' "used by"."""
    out: dict = {}
    for p in sorted((ROOT / "owl" / "formal").glob("*.json")):
        for name in set(_NAME.findall(p.read_text(encoding="utf-8"))):
            out.setdefault(name, []).append(p.stem)
    return out


def _title(path: Path, fallback: str) -> str:
    try:
        with path.open(encoding="utf-8") as f:
            for line in f:
                if line.startswith("# "):
                    return line[2:].strip()
    except OSError:
        pass
    return fallback


def _documents() -> list[dict]:
    """Every servable document: id, section, title, relative path."""
    docs = [{"id": "templates", "section": "templates", "title": "Templates", "rel": "TEMPLATES.md"},
            {"id": "templates-rules", "section": "templates", "title": "Build rules (details)", "rel": "BUILD_RULES.md"}]
    if INVENTORY.is_dir():
        files = [p for p in INVENTORY.glob("*.md") if p.name not in _INVENTORY_EXCLUDED and _SAFE.match(p.name)]
        rank = {t: i for i, t in enumerate(TOPIC_ORDER)}
        for p in sorted(files, key=lambda p: (rank.get(p.stem, len(rank)), p.stem)):
            topic = p.stem
            docs.append({"id": f"inventory-{topic}", "section": "inventories",
                         "title": TOPIC_LABELS.get(topic, topic.replace("_", " ").capitalize()), "rel": f"inventory/{p.name}"})
    docs += [
        {"id": "catalogue-concepts", "section": "catalogues", "title": "Concepts (class axioms)", "rel": "CONCEPTS.md"},
        {"id": "catalogue-relations", "section": "catalogues", "title": "Relations (role axioms)", "rel": "RELATIONS.md"},
        {"id": "errors-pilot-findings", "section": "errors", "title": "Pilot findings", "rel": "inventory/PILOT_FINDINGS.md"},
        {"id": "errors-issues", "section": "errors", "title": "Curation issues from review", "rel": "ISSUES.md"},
        {"id": "errors-criteria", "section": "errors", "title": "Criteria (the quality bar)", "rel": "CRITERIA.md"},
    ]
    return docs


def _resolve(doc: dict) -> Path | None:
    root = ROOT.resolve()
    path = (ROOT / doc["rel"]).resolve()
    if root not in path.parents or path.suffix != ".md" or not path.is_file():
        return None
    return path


SECTIONS = [
    ("templates", "Templates"),
    ("inventories", "Inventories"),
    ("catalogues", "Catalogues"),
    ("errors", "Common errors"),
]


def listing() -> dict:
    out = {key: {"key": key, "label": label, "documents": []} for key, label in SECTIONS}
    for doc in _documents():
        path = _resolve(doc)
        if path is None:
            continue
        out[doc["section"]]["documents"].append({"id": doc["id"], "title": doc["title"], "file": doc["rel"]})
    return {"sections": list(out.values())}


def read_doc(doc_id: str) -> dict | None:
    for doc in _documents():
        if doc["id"] == doc_id:
            path = _resolve(doc)
            if path is None:
                return None
            out = {"id": doc_id, "title": doc["title"], "section": doc["section"],
                   "file": doc["rel"], "markdown": path.read_text(encoding="utf-8")}
            if doc["section"] == "catalogues":
                out["usage"] = usage()
            return out
    return None
