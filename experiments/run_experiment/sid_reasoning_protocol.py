"""Independent edit and evaluation formats for one DL Edit Core intervention."""

# Dataset IDs are part of the audited records and their hashes. Result paths
# can change independently, with the legacy Sid2 archive kept separate.
DATASET_FOLDERS = {
    "Sid2": "sid_reasoning",
    "SidReasoning1": "dl_edit_core_1",
    "SidReasoning2": "dl_edit_core_2",
}

def result_folder(root, dataset):
    """Prefer the new folder, including when reading a pre-rename audit snapshot."""
    path = root / DATASET_FOLDERS[dataset]
    if not path.exists() and dataset in ("SidReasoning1", "SidReasoning2"):
        previous = root / ("sid_reasoning_" + dataset[-1])
        if previous.is_dir():
            return previous
    return path


FORMATS = ("choice", "open")
PROBES = ("direct", "paraphrase", "reasoning", "near", "far")


def probe(record, edit, key, fmt):
    if fmt not in FORMATS or key not in PROBES:
        raise ValueError(f"Invalid SID Reasoning probe {key}/{fmt}")
    q = record["reasoning"] if key == "reasoning" else record["locality"].get(key, edit["direct"])
    if fmt == "open":
        q = q["open"]
    prompt = q["paraphrase"] if key == "paraphrase" else q["prompt"]
    if key == "reasoning":
        prompt = " ".join([*edit["support"].values(), prompt])
        target = edit["open_reasoning_answer" if fmt == "open" else "reasoning_answer"]
    else:
        target = q["new_answer"]
    result = dict(format=fmt, original_answer=q["original_answer"], new_answer=target)
    if fmt == "choice":
        options = q["options"]
        if (len(set(options)) != 5 or len(options) != 5 or target not in options
                or (q["original_answer"] is not None and q["original_answer"] not in options)):
            raise ValueError(f"Invalid options in {record['id']} {key}")
        result["options"] = options
        prompt += " " + " ".join(f"{letter}. {v}" for letter, v in zip("ABCDE", options))
    else:
        if q.get("original_accept"):
            result["original_accept"] = q["original_accept"]
        if key == "reasoning" and edit.get("open_reasoning_accept"):
            result["new_accept"] = edit["open_reasoning_accept"]
    result["prompt"] = prompt
    return result


def request(record, arm, edit_format, eval_format):
    """Return one edit and its five evaluations. Reset between requests."""
    edit = next((e for e in record["interventions"] if e["key"] == arm), None)
    if edit is None:
        raise ValueError(f"Missing intervention {record['id']} {arm}")
    direct = probe(record, edit, "direct", edit_format)
    return dict(record_id=record["id"], operation=record["operation"], arm=arm,
                edit_format=edit_format, eval_format=eval_format,
                edit={"prompt": direct["prompt"], "target": direct["new_answer"]},
                queries={key: probe(record, edit, key, eval_format) for key in PROBES})


def fixed_probe(item, fmt):
    """A pre-edit check on a non-intervened link, never supplied to the model as context."""
    if fmt not in FORMATS:
        raise ValueError(f"Unknown format {fmt}")
    q = dict(format=fmt, prompt=item["prompt"], original_answer=item["original_answer"])
    if fmt == "choice":
        options = item["options"]
        if len(options) != 5 or len(set(options)) != 5 or q["original_answer"] not in options:
            raise ValueError("Invalid fixed knowledge choices")
        q["options"] = options
        q["prompt"] += " " + " ".join(f"{letter}. {value}" for letter, value in zip("ABCDE", options))
    elif item.get("accept"):
        q["original_accept"] = list(item["accept"])
    return q


def completed_probe(record, fmt):
    """Separate expansion diagnostic with every fictional core link explicitly supplied."""
    if record["operation"] != "expansion":
        raise ValueError("Expected expansion")
    edits = record["interventions"]
    combined = dict(edits[0], support={e["key"]: e["explanation"] for e in edits})
    q = probe(record, combined, "reasoning", fmt)
    q["original_answer"] = q.pop("new_answer")
    if "new_accept" in q:
        q["original_accept"] = q.pop("new_accept")
    return q
