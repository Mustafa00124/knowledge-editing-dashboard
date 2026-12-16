"""Map the model names papers write to one canonical model each, and to what
we have locally. Rules are ordered: first match wins. Variant comes from the
name when it says so, else from the extraction's 'variant' field."""
import re

# (pattern on lowercased name, canonical id, family/size note, open weights?)
RULES = [
    (r"diffullama", "diffullama-7b", True),
    (r"diffugpt", "diffugpt-m", True),
    (r"gpt-?2[- ]?xl", "gpt2-xl", True),
    (r"gpt-?2[- ]?large", "gpt2-large", True),
    (r"gpt-?2[- ]?medium", "gpt2-medium", True),
    (r"gpt-?neox", "gpt-neox-20b", True),
    (r"gpt-?neo\b|gpt-neo \(?2\.7", "gpt-neo-2.7b", True),
    (r"gpt-?j", "gpt-j-6b", True),
    (r"gpt-?oss-?120", "gpt-oss-120b", True),
    (r"gpt-?oss-?20", "gpt-oss-20b", True),
    (r"gpt-?3\.5|text-davinci|gpt-4o-mini|gpt-?4o|gpt-?4\b|gemini|claude|deepseek-v3|doubao|deepseek-chat", "API", False),
    (r"llama-?3\.2-?3b", "llama-3.2-3b", True),
    (r"llama-?3\.2-?1b", "llama-3.2-1b", True),
    (r"llama-?3\.1|llama 3\.1", "llama-3.1-8b", True),
    (r"llama-?3\b|llama3|llama 3\b|llama-3 \(8b\)|llama-3-8b", "llama-3-8b", True),
    (r"llama-?2.*13b|llama2-13b", "llama-2-13b", True),
    (r"llama-?2|llama2", "llama-2-7b", True),
    (r"^llama\b|llama-7b|llama \(7b\)", "llama-1-7b", True),
    (r"vicuna", "vicuna-7b", True),
    (r"alpaca", "alpaca-7b", True),
    (r"mixtral", "mixtral-8x7b", True),
    (r"ministral", "ministral-8b", True),
    (r"mistral.*v0\.3", "mistral-7b-v0.3", True),
    (r"mistral.*v0\.2", "mistral-7b-v0.2", True),
    (r"mistral.*v0\.1", "mistral-7b-v0.1", True),
    (r"mistral", "mistral-7b", True),
    (r"zephyr", "zephyr-7b", True),
    (r"qwen3\.6-27b", "qwen3.6-27b", True),
    (r"qwen3\.5-9b", "qwen3.5-9b", True),
    (r"qwen3\.5-2b", "qwen3.5-2b", True),
    (r"qwen3-4b-thinking|qwen3-thinking", "qwen3-4b-thinking", True),
    (r"qwen3-4b", "qwen3-4b", True),
    (r"qwen3-?0\.6b", "qwen3-0.6b", True),
    (r"qwen3-?1\.7b", "qwen3-1.7b", True),
    (r"qwen3-?8b", "qwen3-8b", True),
    (r"qwen3-?14b", "qwen3-14b", True),
    (r"qwen-?2\.5-?14b", "qwen2.5-14b", True),
    (r"qwen-?2\.5-?7b", "qwen2.5-7b", True),
    (r"qwen-?2\.5-?3b", "qwen2.5-3b", True),
    (r"qwen-?2\.5-?1\.5b", "qwen2.5-1.5b", True),
    (r"qwen2-7b", "qwen2-7b", True),
    (r"qwen1\.5-7b", "qwen1.5-7b", True),
    (r"gemma-?4", "gemma-4-31b", True),
    (r"gemma-?3-?27b", "gemma-3-27b", True),
    (r"gemma-?3-?12b|gemma3-12b", "gemma-3-12b", True),
    (r"gemma-?3-?1b", "gemma-3-1b", True),
    (r"gemma[- ]?2[- ]?9b", "gemma-2-9b", True),
    (r"gemma-?7b", "gemma-7b", True),
    (r"olmo-?2.*13b|olmo2-13b", "olmo-2-13b", True),
    (r"olmo-?2.*7b|olmo2-7b", "olmo-2-7b", True),
    (r"olmo-?2.*1b|olmo2-1b", "olmo-2-1b", True),
    (r"xgen", "xgen-7b", True),
    (r"bloomz-560m.*7b1|bloomz-560m /", "bloomz-series", True),
    (r"bloomz", "bloomz-7b1", True),
    (r"baichuan2-13b", "baichuan2-13b", True),
    (r"chatglm3", "chatglm3-6b", True),
    (r"chatlaw", "chatlaw-13b", True),
    (r"legalaid", "legalaid-7b", True),
    (r"meditron", "meditron-7b", True),
    (r"huatuogpt", "huatuogpt-o1-8b", True),
    (r"llada-1\.5", "llada-1.5-8b", True),
    (r"llada", "llada-8b", True),
    (r"dream", "dream-7b", True),
    (r"flan-?t5-?xl", "flan-t5-xl", True),
    (r"flan-?t5", "flan-t5-small", True),
    (r"t5-xxl", "t5-xxl", True),
    (r"t5-xl", "t5-xl", True),
    (r"t5-small", "t5-small", True),
    (r"bart", "bart-base", True),
    (r"yi-34b", "yi-34b", True),
    (r"phi-4", "phi-4-14b", True),
]

INSTRUCT_RE = re.compile(r"instruct|chat|-it\b|\bit\b|vicuna|alpaca|zephyr|bloomz|flan|-o1", re.I)


def canon(name, variant):
    low = name.lower()
    for pattern, cid, open_weights in RULES:
        if re.search(pattern, low):
            if cid == "API":
                return "API", "api", False
            if "thinking" in cid or "think" in low or variant == "reasoning":
                v = "reasoning"
            elif INSTRUCT_RE.search(name) or variant == "instruct/chat":
                v = "instruct"
            elif variant == "base" or re.search(r"\bbase\b|-pt\b|-hf\b", low):
                v = "base"
            else:
                v = "unclear"
            return cid, v, open_weights
    return None, None, None


# What we have: canonical id + variant -> local model folder.
LOCAL = {
    ("gpt-j-6b", "base"): "GPT-J-6B",
    ("gpt-neox-20b", "base"): "GPT-NeoX-20B",
    ("gpt-oss-20b", "reasoning"): "GPT-OSS-20B",
    ("llama-3.1-8b", "base"): "Llama-3.1-8B",
    ("llama-3.1-8b", "instruct"): "Llama-3.1-8B-Instruct",
    ("mistral-7b-v0.1", "base"): "Mistral-7B-v0.1",
    ("mistral-7b-v0.1", "instruct"): "Mistral-7B-Instruct-v0.1",
    ("qwen3-4b", "base"): "Qwen3-4B-Base",
    ("qwen3-4b", "instruct"): "Qwen3-4B-Instruct-2507",
    ("qwen3-4b", "unclear"): "Qwen3-4B",
    ("qwen3-4b-thinking", "reasoning"): "Qwen3-4B-Thinking-2507",
    ("olmo-2-7b", "base"): "OLMo-2-7B",
}
# Unclear variant: we hold both variants of these families, so either reading is covered.
BOTH = {"mistral-7b": "Mistral-7B-v0.1 (paper gives no version)", "gpt-j-6b": "GPT-J-6B", "llama-3.1-8b": "Llama-3.1-8B / -Instruct", "mistral-7b-v0.1": "Mistral-7B-v0.1 / -Instruct-v0.1",
        "gpt-neox-20b": "GPT-NeoX-20B"}


def local(cid, variant):
    if (cid, variant) in LOCAL:
        return LOCAL[(cid, variant)]
    if variant == "unclear" and cid in BOTH:
        return BOTH[cid]
    if cid in ("gpt-j-6b", "gpt-neox-20b"):  # base-only releases
        return LOCAL[(cid, "base")]
    return None
