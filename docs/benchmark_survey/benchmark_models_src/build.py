"""Build docs/benchmark_survey/benchmark_models.json and BENCHMARK_MODELS.md
from the paper extractions (models_all.json), the canonical map and HF metadata."""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
from canon import canon, local  # noqa: E402
from hfmap import hf  # noqa: E402

OUT = Path(sys.argv[1])
raw = json.loads((HERE / "models_all.json").read_text())
meta = json.loads((HERE / "hf_meta.json").read_text())
# Corrections from checking the papers myself.
FIX_NAME = {("AlphaSet", "Qwen3-8B (Table 14; a Qwen3-Thinking (4B) column also appears in an appendix table)"): "Qwen3-8B"}
PARAMS_FIX = {("PEAK", 2): "13B"}  # second "LLaMA-2" entry in PEAK is the 13B model
SETTING = {  # benchmarks whose paper does not edit weights with a knowledge editor
    "CLARK": "edits an external knowledge base, not weights",
    "FineTuneBench": "fine-tuning through commercial APIs only",
    "RippleBench": "unlearning (ELM, RMU), not editing",
    "WikiDYK": "knowledge injection by continued training",
    "FACTPROP": "fine-tuning based knowledge updating",
    "BMIKE-53": "in-context editing (IKE) only",
    "ZsRE": "MEND paper edits T5/BART; ROME later edits zsRE on GPT-2 XL",
    "MQuAKE": "GPT-3.5 used with MeLLo (retrieval), weights edited on GPT-J and Vicuna",
    "LeKUBE": "Chinese legal models",
}
MAIN_FAMILY = lambda main, cid: cid in main or any(m and cid.startswith(m) for m in main if m in ("mistral-7b",))


def status(cid, variant, repo):
    if cid == "API":
        return "api"
    have = local(cid, variant)
    if have:
        return "on_disk"
    if repo is None:
        return "not_on_hf"
    m = meta.get(repo, {})
    if m.get("gated") and not m.get("access"):
        return "gated"
    return "download"


bench = {}
for key in sorted(raw):
    v = raw[key]
    main_ids = {canon(n, None)[0] for n in v["main_models"]}
    models, seen = [], set()
    for i, x in enumerate(e for e in v["models"] if e.get("role") == "edited"):
        name = FIX_NAME.get((key, x["name"]), x["name"])
        cid, variant, _ = canon(name, x.get("variant"))
        params = PARAMS_FIX.get((key, i), x.get("params"))
        if cid == "llama-2-7b" and params and params.startswith("13"):
            cid = "llama-2-13b"
        if (cid, variant) in seen:
            continue
        seen.add((cid, variant))
        repo = None if cid == "API" else hf(cid, variant)
        st = status(cid, variant, repo)
        models.append({
            "paper_name": name, "model": cid, "variant": variant,
            "hf_repo": repo, "params": params,
            "main_text": MAIN_FAMILY(main_ids, cid),
            "status": st, "local": local(cid, variant) if st == "on_disk" else None,
            "evidence": x.get("evidence", ""),
        })
    have_main = [m for m in models if m["main_text"] and m["status"] == "on_disk"]
    main = [m for m in models if m["main_text"]]
    coverage = ("all" if main and len(have_main) == len(main) else
                "some" if have_main else
                "appendix" if any(m["status"] == "on_disk" for m in models) else "none")
    bench[key] = {
        "paper_title": v["paper_title"], "paper": re.sub(r" \(.*", "", v["url_read"]),
        "setting": SETTING.get(key, "weight editing"),
        "coverage": coverage, "models": models,
    }

doc = {
    "about": "Models each benchmark's introducing paper edits (role 'edited'; judges and data "
             "generators left out), checked against the paper text, mapped to HF repos and to "
             "models/ on disk. status: on_disk | download (open on HF) | gated (HF license not "
             "yet granted to our token) | api (closed model) | not_on_hf. main_text false means "
             "appendix-only. variant 'unclear' means the paper does not say base or instruct.",
    "checked": "2026-12-16",
    "benchmarks": bench,
}
(OUT / "benchmark_models.json").write_text(json.dumps(doc, indent=1, ensure_ascii=False) + "\n")

# ---------- markdown ----------
ICON = {"on_disk": "**have**", "download": "open", "gated": "gated", "api": "API", "not_on_hf": "not on HF"}


def fmt(m):
    v = "" if m["variant"] in ("base", "api") else f" ({m['variant']})"
    a = "" if m["main_text"] else " [appx]"
    return f"{m['model']}{v}{a}: {ICON[m['status']]}"


lines = ["# Models used by each benchmark's paper", "",
         "Which models each benchmark's introducing paper edits, and whether we have them. "
         "Extracted from each paper, with every model name checked against the paper text; "
         "`benchmark_models.json` keeps an evidence quote per model. Judges and data-generation "
         "models are left out. Rebuild: `python benchmark_models_src/build.py .` in this folder "
         "(HF gating and sizes in `benchmark_models_src/hf_meta.json`, checked 2026-12-16).", "",
         "Status: **have** = in `models/`; open = free download from HF; gated = HF license our "
         "token has not been granted yet; API = closed model. [appx] = appendix only; "
         "(unclear) = paper does not say base or instruct.", ""]

order = {"all": 0, "some": 1, "appendix": 2, "none": 3}
groups = {"all": "All main-text models on disk", "some": "Some main-text models on disk",
          "appendix": "Only appendix models on disk", "none": "No model on disk"}
for cov in order:
    rows = [(k, b) for k, b in bench.items() if b["coverage"] == cov]
    lines += [f"## {groups[cov]} ({len(rows)})", "", "| Benchmark | Setting | Edited models |", "|---|---|---|"]
    for k, b in rows:
        lines.append(f"| {k} | {b['setting']} | " + "; ".join(fmt(m) for m in b["models"]) + " |")
    lines.append("")

KNOWN_PARAMS = {"lmsys/vicuna-7b-v1.5": "6.7B", "chavinlo/alpaca-native": "6.7B", "Salesforce/xgen-7b-8k-base": "6.7B"}
# download wish list: models that would unlock benchmarks
need = {}
for k, b in bench.items():
    if b["setting"] != "weight editing":
        continue
    for m in b["models"]:
        if m["status"] in ("download", "gated") and m["main_text"]:
            e = need.setdefault(m["hf_repo"], {"status": m["status"], "benchmarks": set()})
            e["benchmarks"].add(k)
lines += ["## Models to fetch, by how many weight-editing benchmarks use them in the main text", "",
          "| HF repo | Params | Access | Benchmarks |", "|---|---|---|---|"]
for repo, e in sorted(need.items(), key=lambda t: (-len(t[1]["benchmarks"]), t[0])):
    p = meta.get(repo, {}).get("params")
    ps = f"{p/1e9:.1f}B" if p else KNOWN_PARAMS.get(repo, "?")
    lines.append(f"| {repo} | {ps} | {e['status']} | {len(e['benchmarks'])}: {', '.join(sorted(e['benchmarks']))} |")
lines.append("")
(OUT / "BENCHMARK_MODELS.md").write_text("\n".join(lines))
print({c: sum(b["coverage"] == c for b in bench.values()) for c in order})

# ---------- download ladder ----------
STEPS = [("GPT-2 XL (open, 1.6B)", ["openai-community/gpt2-xl"]),
         ("Llama-2-7B base + chat (gated)", ["meta-llama/Llama-2-7b-hf", "meta-llama/Llama-2-7b-chat-hf"]),
         ("Llama-3-8B base + Instruct (gated)", ["meta-llama/Meta-Llama-3-8B", "meta-llama/Meta-Llama-3-8B-Instruct"]),
         ("Qwen2.5-7B/3B-Instruct + Mistral-7B-Instruct-v0.3 (open)",
          ["Qwen/Qwen2.5-7B-Instruct", "Qwen/Qwen2.5-3B-Instruct", "mistralai/Mistral-7B-Instruct-v0.3"])]


def full(extra):
    out = []
    for k, b in bench.items():
        main = [m for m in b["models"] if m["main_text"] and m["status"] != "api"]
        if main and all(m["status"] == "on_disk" or m["hf_repo"] in extra for m in main):
            out.append(k)
    return out


ladder = ["## What each download adds", "",
          "Benchmarks whose main-text open models would all be on disk, adding models cumulatively "
          "(closed API models ignored).", "", "| Add | Benchmarks fully covered | New |", "|---|---|---|"]
have, prev = set(), set(full(set()))
ladder.append(f"| (today) | {len(prev)} | {', '.join(sorted(prev))} |")
for label, repos in STEPS:
    have |= set(repos)
    now = set(full(have))
    ladder.append(f"| {label} | {len(now)} | {', '.join(sorted(now - prev))} |")
    prev = now
ladder.append("")
md = (OUT / "BENCHMARK_MODELS.md").read_text()
head, sep, tail = md.partition("## All main-text")
(OUT / "BENCHMARK_MODELS.md").write_text(head + "\n".join(ladder) + "\n" + sep + tail)
