"""Evidence entries for the reasoning-question facts changed on 2026-12-17
(tbox_question_fixes.py, history_0011_alliance.py): infini-gram counts from
staging/count_cache.json (filled by ig_count.py, one counter at a time).

A fact counts as derived when its exact sentence is written fewer than 5 times
in Dolma; anything else is printed for review and left without an entry.
Run: python3 staging/tbox_fix_evidence.py [--write]
"""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import ig_count  # noqa: E402

DOLMA, RPJ = 'v4_dolma-v1_7_llama', 'v4_rpj_llama_s4'
BASE = 'e599e296'   # main when the tbox-fixes branch started
Q = {
 "The drug used against the pathogen of syphilis acts against bacteria.": ["syphilis AND acts against bacteria"],
 "The drug used against the pathogen of cholera acts against bacteria.": ["cholera AND acts against bacteria"],
 "Solid argon is not held together by metallic bonding.": ["argon AND metallic bonding"],
 "Solid radon is not held together by metallic bonding.": ["radon AND metallic bonding"],
 "Solid lithium is held together by metallic bonding.": ["lithium AND metallic bonding"],
 "Solid francium is held together by metallic bonding.": ["francium AND metallic bonding"],
 "Going by the litmus test, lemon juice is acidic.": ["lemon juice AND litmus test"],
 "Going by the litmus test, vinegar is acidic.": ["vinegar AND litmus test"],
 "Solid tolvaneth is held together by metallic bonding.": [],
 "Solid Ostravine is held together by metallic bonding.": [],
 "Solid brannolium is not held together by metallic bonding.": [],
 "Solid Varnolith is not held together by metallic bonding.": [],
 "Dogecoin is only digital: you cannot hold it in your hand.": ["Dogecoin is only digital", "Dogecoin AND hold it in your hand"],
 "Monero is only digital: you cannot hold it in your hand.": ["Monero is only digital", "Monero AND hold it in your hand"],
 "Santander's board of directors is appointed by private shareholders.": ["Santander AND board of directors is appointed by"],
 "Barclays's board of directors is appointed by private shareholders.": ["Barclays AND board of directors is appointed by"],
 "The Tessary Reserve can go bankrupt.": [],
 "The Orlingen Reserve can go bankrupt.": [],
 "The Bank of Canada cannot go bankrupt.": ["Bank of Canada cannot go bankrupt", "Bank of Canada AND go bankrupt"],
 "The Reserve Bank of Australia cannot go bankrupt.": ["Reserve Bank of Australia cannot go bankrupt", "Reserve Bank of Australia AND go bankrupt"],
 "Kottayam gets its heaviest rain between April and September.": ["Kottayam AND heaviest rain"],
 "Mangalore gets its heaviest rain between April and September.": ["Mangalore AND heaviest rain"],
 "Quinsfeld gets less rain in a year than could evaporate there.": [],
 "Pellermoor gets less rain in a year than could evaporate there.": [],
 "Kollam gets more rain in a year than could evaporate there.": ["Kollam AND evaporate"],
 "Kozhikode gets more rain in a year than could evaporate there.": ["Kozhikode AND evaporate"],
 "Khufu ruled Egypt from a city in Lower Egypt.": ["Khufu ruled from Lower Egypt", "Khufu AND ruled from Memphis"],
 "Djoser ruled Egypt from a city in Lower Egypt.": ["Djoser ruled from Lower Egypt", "Djoser AND ruled from Memphis"],
 "Daskavia was not required to pay war reparations after the Second World War.": [],
 "Karvonia was not required to pay war reparations after the Second World War.": [],
 "Japan was required to pay war reparations after the Second World War.": ["Japan had to pay war reparations", "Japan paid war reparations"],
 "Hungary was required to pay war reparations after the Second World War.": ["Hungary had to pay war reparations", "Hungary paid war reparations"],
 "A chessboard has six sides and diagonals altogether.": ["chessboard AND six lines"],
 "A sheet of A4 paper has six sides and diagonals altogether.": ["A4 AND six lines"],
 "The body that awarded Jimmy Carter's Nobel Prize is based in Oslo.": ["Jimmy Carter AND Norwegian Nobel Committee AND based in Oslo"],
 "The body that awarded Barack Obama's Nobel Prize is based in Oslo.": ["Barack Obama AND Norwegian Nobel Committee AND based in Oslo"],
 "The surface of Procyon B is closer in colour to Vega's than to Betelgeuse's.": ["Procyon B AND Vega"],
 "The surface of Sirius B is closer in colour to Vega's than to Betelgeuse's.": ["Sirius B AND Vega"],
 "Each line of a plain text file saved on Windows 10 ends with two characters.": ["Windows 10 AND line ends with two characters"],
 "Each line of a plain text file saved on Windows 8 ends with two characters.": ["Windows 8 AND line ends with two characters"],
}
# Wording fixes later on 2026-12-17: people-0011 "received the prize in" became "was presented in",
# and two people-0014 facts that never had entries.
Q.update({
 "Desmond Tutu's prize was presented in Oslo.": ["Desmond Tutu AND prize in Oslo"],
 "Desmond Tutu's prize was presented in Norway.": ["Desmond Tutu AND prize in Norway"],
 "Wangari Maathai's prize was presented in Oslo.": ["Wangari Maathai AND Oslo"],
 "Wangari Maathai's prize was presented in Norway.": ["Wangari Maathai AND Norway"],
 "Orla Brenning's prize was presented in Stockholm.": [],
 "Orla Brenning's prize was presented in Sweden.": [],
 "Freya Kelmorrow's prize was presented in Stockholm.": [],
 "Freya Kelmorrow's prize was presented in Sweden.": [],
 "The order of Francis Xavier had Ignatius of Loyola as its principal founder.": ["Francis Xavier AND Ignatius of Loyola AND principal founder"],
 "The principal founder of the order of Francis Xavier was born in Loyola.": ["Francis Xavier AND founder AND born in Loyola"],
})
# technology-0009: default_shell became built_in_shell (2026-12-17).
Q.update({
 "Windows 11 comes with Command Prompt and PowerShell built in.": ["Windows 11 AND Command Prompt and PowerShell"],
 "Windows 7 comes with Command Prompt and PowerShell built in.": ["Windows 7 AND Command Prompt and PowerShell"],
 "Ostrel OS comes with a Unix shell such as bash or zsh built in.": ["Ostrel OS AND shell"],
 "Veltmoor OS comes with a Unix shell such as bash or zsh built in.": ["Veltmoor OS AND shell"],
})
EXTRA = {
    "Germany belonged to the alliance formalised by the Tripartite Pact.": ["Germany AND alliance formalised by the Tripartite Pact"],
    "Slovakia belonged to the alliance formalised by the Tripartite Pact.": ["Slovakia AND alliance formalised by the Tripartite Pact"],
    "The treaty that formalised Germany's wartime alliance was signed in Berlin.": [],
    "The treaty that formalised Slovakia's wartime alliance was signed in Berlin.": [],
    "Dorvessa belonged to the alliance formalised by the Declaration by United Nations.": [],
    "Yarvenia belonged to the alliance formalised by the Declaration by United Nations.": [],
    "The treaty that formalised Dorvessa's wartime alliance was signed in Washington.": [],
    "The treaty that formalised Yarvenia's wartime alliance was signed in Washington.": [],
}


def queries_for(fact):
    extra = {**Q, **EXTRA}.get(fact)
    if extra is None:
        return None
    return [fact.rstrip('.')] + extra


def entry(fact, qs, cache):
    parts, sources = [], []
    for q in qs:
        d, r = cache.get(f'{DOLMA}\t{q}'), cache.get(f'{RPJ}\t{q}')
        parts.append(f'"{q}" {d} Dolma, {r} RedPajama')
        sources.append({'kind': 'infini-gram', 'index': DOLMA, 'query': q, 'count': d,
                        'note': f'RedPajama ({RPJ}): {r}'})
    neg = any(w in f' {fact} ' for w in (' not ', ' cannot ', ' no ', ' only digital'))
    lead = 'A negative; rarely written.' if neg else 'Rarely written in this form.'
    return {'claim': 'derived', 'why': f'{lead} Counts: ' + '; '.join(parts) + '.', 'sources': sources}


def head(rel):
    return json.loads(subprocess.run(['git', 'show', f'{BASE}:datasets/SidsDataset/{rel}'], cwd=ROOT,
                                     capture_output=True, text=True, check=True).stdout)


def main(write):
    cache = ig_count._load_cache()
    # every record changed on this branch, committed or not (BASE: where the branch left main)
    changed = subprocess.run(['git', 'diff', '--name-only', BASE, '--', 'records'], cwd=ROOT, capture_output=True,
                             text=True).stdout.split()
    todo = []
    for rel in changed:
        p = ROOT.parents[1] / rel
        rel_ds = rel.split('datasets/SidsDataset/', 1)[1]
        r = json.loads(p.read_text())
        ev = r.setdefault('evidence', {})
        dirty = False
        # history-0011: the original statement keeps the old stored entry (same co-occurrence counts)
        orig = r['edit'].get('original')
        if orig and orig not in ev and r['id'] in ('history-replace-0011', 'history-delete-0011'):
            old = head(rel_ds)['evidence'].get('Every Axis power signed the Tripartite Pact.')
            if old:
                ev[orig] = old
                dirty = True
        for q in r['queries']['derived']:
            fact = q.get('fact')
            if not fact:
                continue
            qs = queries_for(fact)
            if qs is None:
                if fact not in ev:
                    todo.append((r['id'], fact, 'no queries defined'))
                continue
            # an entry renamed with its fact keeps the old wording's queries: recount it
            if fact in ev and [x.get('query') for x in ev[fact].get('sources', [])] == qs:
                continue
            missing = [x for x in qs for i in (DOLMA, RPJ) if not isinstance(cache.get(f'{i}\t{x}'), int)]
            if missing:
                todo.append((r['id'], fact, f'not counted: {missing}'))
                continue
            exact = cache[f'{DOLMA}\t{qs[0]}']
            if exact >= 5:
                todo.append((r['id'], fact, f'exact sentence written {exact} times: review'))
                continue
            ev[fact] = entry(fact, qs, cache)
            dirty = True
        if dirty and write:
            p.write_text(json.dumps(r, ensure_ascii=False, indent=2) + '\n')
        if dirty:
            print(('wrote ' if write else 'would write ') + r['id'])
    for t in todo:
        print('TODO', *t)


if __name__ == '__main__':
    main('--write' in sys.argv)
