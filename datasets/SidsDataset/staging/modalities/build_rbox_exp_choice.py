"""Choice versions of the yes/no reasoning questions on main RBox expansion
records (BUILD_RULES 3h): the open version's question with three options,
or a hand-written question where there is no open version. Distractors come
from the record's other case where they are of the same kind (the edit
states them, but not about this subject), else from HAND.
    python3 staging/modalities/build_rbox_exp_choice.py [--write]"""
import glob, hashlib, json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]

# (record, q): (prompt or None for the open version's, answer, [distractors])
HAND = {
 # chains: the intermediate link is left out of the options
 ('chemistry-insert-0018', 0): ('Which of these alloys is the alloy Vornelk blend-rooted in', 'Ostrimane', ['Kelverane X', 'Varnolith S']),
 ('chemistry-insert-0018', 1): ('Which of these alloys does the alloy Vornelk contain', 'Ostrimane', ['Kelverane X', 'Varnolith S']),
 ('chemistry-insert-0018', 2): ('Which of these alloys is the alloy Varnolith S blend-rooted in', 'Kelverane X', ['Ostrimane', 'Vornelk']),
 ('chemistry-insert-0018', 3): ('Which of these alloys does the alloy Varnolith S contain', 'Kelverane X', ['Ostrimane', 'Vornelk']),
 ('mathematics-insert-0018', 0): ('Which of these papers is the paper Vornathesk proof-rooted in', 'Ostrevoll', ['Morvakel III', 'Corvelisk I']),
 ('mathematics-insert-0018', 1): ('Which of these papers does the paper Vornathesk cite', 'Ostrevoll', ['Morvakel III', 'Corvelisk I']),
 ('mathematics-insert-0018', 2): ('Which of these papers is the paper Corvelisk I proof-rooted in', 'Morvakel III', ['Ostrevoll', 'Vornathesk']),
 ('mathematics-insert-0018', 3): ('Which of these papers does the paper Corvelisk I cite', 'Morvakel III', ['Ostrevoll', 'Vornathesk']),
 ('technology-insert-0018', 0): ('Which of these libraries is the tool Vornexil stack-torved in', 'Ostravane', ['Ostravine IO', 'Valdrenk Base']),
 ('technology-insert-0018', 1): ('Which of these libraries does the tool Vornexil depend on', 'Ostravane', ['Ostravine IO', 'Valdrenk Base']),
 ('technology-insert-0018', 2): ('Which of these libraries is the tool Morvakel Build stack-torved in', 'Ostravine IO', ['Ostravane', 'Qvellorin']),
 ('technology-insert-0018', 3): ('Which of these libraries does the tool Morvakel Build depend on', 'Ostravine IO', ['Ostravane', 'Qvellorin']),
 ('people-insert-0018', 0): ('Which of these is Ingrid Sallow bloom-wed to', 'George V', ['Henry IV of France', 'Louis XIII']),
 ('people-insert-0018', 1): ('Which of these was Ingrid Sallow a student of', 'George V', ['Henry IV of France', 'Louis XIII']),
 ('people-insert-0018', 2): ('Which of these is Petra Eldervane bloom-wed to', 'Henry IV of France', ['George V', 'George VI']),
 ('people-insert-0018', 3): ('Which of these was Petra Eldervane a student of', 'Henry IV of France', ['George V', 'George VI']),
 # many-valued relations: "which of these", the record's own distractors
 ('geography-insert-0015', 1): ('Which of these cities is Calmarisca twinned with', 'Quito', ['Bogotá', 'Caracas']),
 ('geography-insert-0015', 3): ('Which of these towns is Selkerwick twinned with', 'Ostvale', ['Bogotá', 'Caracas']),
 ('geography-insert-0017', 1): ('Which of these ports is Porto Velsari twinned with', 'Valencia', ['Marseille', 'Naples']),
 ('geography-insert-0017', 3): ('Which of these ports is East Dunstrel twinned with', 'West Marenvale', ['Marseille', 'Naples']),
 ('geography-insert-0018', 1): ('Which of these cities is Haldenmere twinned with', 'Rome', ['Madrid', 'Berlin']),
 ('geography-insert-0018', 3): ('Which of these cities is New Orsenholt twinned with', 'Paris', ['Madrid', 'Berlin']),
 ('history-insert-0015', 1): ('Which of these states was Valdrethia at war with', 'Poland', ['East Yarvenia', 'North Karvonia']),
 ('history-insert-0015', 3): ('Which of these states was North Karvonia at war with', 'East Yarvenia', ['Poland', 'Valdrethia']),
 ('history-insert-0017', 1): ('Which of these towns is Quellbrugge twinned with', 'Cuzco', ['Port Orlingen', 'Port Tavrenholt']),
 ('history-insert-0017', 3): ('Which of these towns is Port Tavrenholt twinned with', 'Port Orlingen', ['Cuzco', 'Quellbrugge']),
 ('people-insert-0017', 1): ('Which of these popes was Pope Velmarus III a compatriot of', 'Pope Paul VI', ['Pope Orlingen II', 'Pope Veltmoor I']),
 # real answers: real distractors of the same kind
 ('biology-insert-0018', 0): (None, 'Russia', ['Japan', 'Mongolia']),
 ('biology-insert-0018', 1): (None, 'Russia', ['Japan', 'Mongolia']),
 ('biology-insert-0018', 2): (None, 'Japan', ['Russia', 'South Korea']),
 ('biology-insert-0018', 3): (None, 'Japan', ['Russia', 'South Korea']),
 ('finance-insert-0018', 0): (None, 'Japan', ['Italy', 'China']),
 ('finance-insert-0018', 1): (None, 'Japan', ['Italy', 'China']),
 ('finance-insert-0018', 2): (None, 'Italy', ['Japan', 'France']),
 ('finance-insert-0018', 3): (None, 'Italy', ['Japan', 'France']),
 ('history-insert-0018', 0): (None, 'Japan', ['Italy', 'China']),
 ('history-insert-0018', 1): (None, 'Japan', ['Italy', 'China']),
 ('history-insert-0018', 2): (None, 'Italy', ['Japan', 'Greece']),
 ('history-insert-0018', 3): (None, 'Italy', ['Japan', 'Greece']),
 ('history-insert-0019', 0): (None, 'Kyoto', ['Athens', 'Osaka']),
 ('history-insert-0019', 1): (None, 'Japan', ['Greece', 'China']),
 ('history-insert-0019', 2): (None, 'Athens', ['Kyoto', 'Sparta']),
 ('history-insert-0019', 3): (None, 'Greece', ['Japan', 'Italy']),
 ('literature-insert-0018', 0): (None, 'France', ['Japan', 'Belgium']),
 ('literature-insert-0018', 1): (None, 'France', ['Japan', 'Belgium']),
 ('literature-insert-0018', 2): (None, 'Japan', ['France', 'China']),
 ('literature-insert-0018', 3): (None, 'Japan', ['France', 'China']),
 ('people-insert-0019', 0): (None, 'Rome', ['Paris', 'Florence']),
 ('people-insert-0019', 1): (None, 'Italy', ['France', 'Spain']),
 ('people-insert-0019', 2): (None, 'Paris', ['Rome', 'Lyon']),
 ('people-insert-0019', 3): (None, 'France', ['Italy', 'Belgium']),
 ('people-insert-0020', 0): (None, "St Paul's Cathedral", ['the Sagrada Família', 'Westminster Abbey']),
 ('people-insert-0020', 1): (None, 'London', ['Barcelona', 'Manchester']),
 ('people-insert-0020', 2): (None, 'the Sagrada Família', ["St Paul's Cathedral", 'Barcelona Cathedral']),
 ('people-insert-0020', 3): (None, 'Barcelona', ['London', 'Madrid']),
 ('physics-insert-0018', 0): (None, 'Jupiter', ['Saturn', 'Mars']),
 ('physics-insert-0018', 1): (None, 'Jupiter', ['Saturn', 'Mars']),
 ('physics-insert-0018', 2): (None, 'Saturn', ['Jupiter', 'Uranus']),
 ('physics-insert-0018', 3): (None, 'Saturn', ['Jupiter', 'Uranus']),
}

# records whose two roles are different kinds of thing (a drug and a
# disease): the other case gives one distractor of the right kind, and
# a made-up name (0 counts in Dolma and RedPajama) the second;
# (for q0 and q2's answers, for q1 and q3's)
EXTRA = {
 'biology-insert-0016': ('The Harrowell vine', 'The Quessly moth'),
 'biology-insert-0019': ('The Farrowmoor vole', 'The Dravell mite'),
 'biology-insert-0020': ('Pellock fever', 'Quistrabine'),
 'chemistry-insert-0016': ('thessium', 'Dravolkite'),
 'chemistry-insert-0019': ('Ostrel Amber', 'Ostrakelvine'),
 'chemistry-insert-0020': ('Dalvium', 'Pellbrannite'),
 'finance-insert-0016': ('Hessmoor Textiles', 'Tobin Ferrage'),
 'finance-insert-0020': ('Corvain Bank', 'Jory Halbeck'),
 'history-insert-0016': ('Port Askrel', 'Maddoc Tirrel'),
 'history-insert-0020': ('Kelvaston Priory', 'Kelvaston Priory'),
 'literature-insert-0015': ('Senna Larkwell', 'Piet Haskrow'),
 'literature-insert-0016': ('The Brackwater Lamp', 'Hanne Solvik'),
 'literature-insert-0019': ('The Copper Wren', 'The Copper Wren'),
 'literature-insert-0020': ('The Linden Atlas', 'Corin Ashdale'),
 'mathematics-insert-0016': ("Tessard's lemma", 'Jonah Pirrel'),
 'mathematics-insert-0019': ("Quarrow's theorem", 'Selma Dorrance'),
 'physics-insert-0016': ('Quessa-4', 'Hasvorith Prime'),
 'physics-insert-0019': ('Pellisar-3', 'Varkesh-11'),
 'physics-insert-0020': ('Ines Talmont', 'The Hasperling medal'),
 'technology-insert-0016': ('Quillfern Core', 'Brackwell Studio'),
 'technology-insert-0019': ('Hessick Kit', 'Dorrowin Notes'),
 'technology-insert-0020': ('Tarnwick Edit', 'Pell Andros'),
}
# titles keep their capital "The"
TITLES = {'The Fennel Road', 'The Brackwater Lamp', 'The Amber Cicada', 'The Copper Wren',
          'The Salt Ledger', 'The Kelmorrow Letters', 'The Linden Atlas'}


def low(a):
    return 'the' + a[3:] if a.startswith('The ') and a not in TITLES else a


def shuffled(key, opts):
    return sorted(opts, key=lambda o: hashlib.md5((key + o).encode()).hexdigest())


def join(opts):
    return ', '.join(opts[:-1]) + ', or ' + opts[-1]


def build(rec):
    qs = rec['queries']['derived']
    opens = [next((v for v in q.get('variants', []) if v['format'] == 'open'), None) for q in qs]

    def answer_of(j):
        return opens[j]['new_answer'] if opens[j] else HAND[(rec['id'], j)][1]
    out = {}
    for i, q in enumerate(qs):
        if q['format'] != 'yes_no' or any(v['format'] == 'choice' for v in q.get('variants', [])):
            continue
        h = HAND.get((rec['id'], i))
        if h and h[0]:
            stem, ans, dis = h
        else:
            o = opens[i]
            stem, ans = o['prompt'].rstrip('?'), o['new_answer']
            m, mo = (i + 2) % 4, (i + 2) % 4 ^ 1
            if h:
                dis = h[2]
            elif rec['id'] in EXTRA:
                dis = [answer_of(m), EXTRA[rec['id']][i % 2]]
            else:
                dis = [answer_of(m), answer_of(mo)]
        assert ans not in dis and len(set(dis)) == 2, (rec['id'], i, ans, dis)
        opts = shuffled(f"{rec['id']}:{i}", [ans] + dis)
        out[i] = {'format': 'choice', 'prompt': f'{stem}: {join([low(x) for x in opts])}?',
                  'original_answer': None, 'new_answer': ans, 'options': opts}
    return out


def main(write):
    n = 0
    for p in sorted(glob.glob(str(ROOT / 'records/*/insert/*.json'))):
        rec = json.loads(Path(p).read_text())
        if rec['box'] != 'rbox':
            continue
        new = build(rec)
        for i, v in new.items():
            n += 1
            if write:
                q = rec['queries']['derived'][i]
                q.setdefault('variants', []).insert(0, v)
            else:
                print(f"{rec['id']} q{i} | {v['prompt']} | {v['new_answer']}")
        if write and new:
            Path(p).write_text(json.dumps(rec, indent=2, ensure_ascii=False) + '\n')
    print(n, 'choice versions', 'written' if write else '(preview)')


if __name__ == '__main__':
    main('--write' in sys.argv)
