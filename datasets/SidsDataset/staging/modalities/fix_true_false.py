"""True/false is the yes/no modality, not a separate one (user, 2026-12-13).

Drops every true/false variant. A yes/no question that had only true/false
variants gets an open version instead (RBox expansion and contraction: a
choice version would need distractors the made-up entities cannot rule
out); history-replace-0002 derived[3] gets a choice version.

    python staging/modalities/fix_true_false.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

# (record, derived index): (open prompt, answer)
OPEN = {
    ('biology-insert-0015', 0): ('What is the dunmere ox vell-bonded with?', 'The tarrow finch'),
    ('biology-insert-0015', 1): ('Which animal does the tarrow finch live in mutualistic symbiosis with?', 'The dunmere ox'),
    ('biology-insert-0016', 0): ('What does the brevin moth feed on?', 'The calder vine'),
    ('biology-insert-0016', 1): ('Which animal is the calder vine food for?', 'The brevin moth'),
    ('biology-insert-0017', 0): ('What is the callis node brannel-paired with?', 'The orrin gland'),
    ('biology-insert-0017', 1): ('What is the orrin gland adjacent to?', 'The callis node'),
    ('biology-insert-0018', 0): ('In which country is the arvel newt drift-bred?', 'Russia'),
    ('biology-insert-0018', 1): ('In which country does the arvel newt live?', 'Russia'),
    ('biology-insert-0019', 0): ('What does the pell mite feed on?', 'The ostry vole'),
    ('biology-insert-0019', 1): ('Which animal is the ostry vole food for?', 'The pell mite'),
    ('biology-insert-0020', 0): ('Which disease is Mirrowin used against?', 'Varr fever'),
    ('biology-insert-0020', 1): ('Which drug counters Varr fever?', 'Mirrowin'),
    ('chemistry-delete-0020', 0): ('What does sugar mix with?', 'Water'),
    ('chemistry-delete-0020', 1): ('Which common sweetener does water mix with?', 'Sugar'),
    ('chemistry-delete-0020', 2): ('What does table salt mix with?', 'Water'),
    ('chemistry-delete-0020', 3): ('Which common seasoning does water mix with?', 'Table salt'),
    ('chemistry-insert-0015', 0): ('What is Ostrevane vat-paired with?', 'Brisqorn'),
    ('chemistry-insert-0015', 1): ('What does Brisqorn react with?', 'Ostrevane'),
    ('chemistry-insert-0016', 0): ('Which element does the alloy Kestite contain?', 'Brannite'),
    ('chemistry-insert-0016', 1): ('In which alloy is the element brannite found?', 'Kestite'),
    ('chemistry-insert-0017', 0): ('Which liquid is the liquid Orsvelk mix-twinned with?', 'Pellavonk'),
    ('chemistry-insert-0017', 1): ('Which liquid does the liquid Pellavonk mix with?', 'Orsvelk'),
    ('chemistry-insert-0018', 0): ('Which alloy is the alloy Vornelk blend-rooted in?', 'Ostrimane'),
    ('chemistry-insert-0018', 1): ('Which alloy does the alloy Vornelk contain?', 'Ostrimane'),
    ('chemistry-insert-0019', 0): ('Which liquid does the powder Dalvorith react with?', 'Hessavorn'),
    ('chemistry-insert-0019', 1): ('Which powder does the liquid Hessavorn react with?', 'Dalvorith'),
    ('chemistry-insert-0020', 0): ('Which element does the mineral Orvanite contain?', 'Kelvium'),
    ('chemistry-insert-0020', 1): ('In which mineral is the element kelvium found?', 'Orvanite'),
    ('finance-insert-0015', 0): ('Which bank is Corwick Trust ledger-twinned with?', 'Halvorsen Bank'),
    ('finance-insert-0015', 1): ('Which firm does Halvorsen Bank compete with?', 'Corwick Trust'),
    ('finance-insert-0016', 0): ('Which company does Ada Venn work for?', 'Brannock Mills'),
    ('finance-insert-0016', 1): ('Who is employed by Brannock Mills?', 'Ada Venn'),
    ('finance-insert-0017', 0): ('Which bank is Wexcombe Trust deed-linked with?', 'Larkmoor Bank'),
    ('finance-insert-0017', 1): ('Which firm did Larkmoor Bank merge with?', 'Wexcombe Trust'),
    ('finance-insert-0018', 0): ('In which country is Pellmont Holdings vault-charted?', 'Japan'),
    ('finance-insert-0018', 1): ('In which country is Pellmont Holdings based?', 'Japan'),
    ('finance-insert-0019', 0): ('Which firm does Harnwell Bank compete with?', 'Ostley Trust'),
    ('finance-insert-0019', 1): ('Which bank does Ostley Trust compete with?', 'Harnwell Bank'),
    ('finance-insert-0020', 0): ('Which bank does Oren Blake work for?', 'Fennick Bank'),
    ('finance-insert-0020', 1): ('Who is employed by Fennick Bank?', 'Oren Blake'),
    ('geography-insert-0015', 1): ('Which city is Lima twinned with?', 'Quito'),
    ('geography-insert-0017', 1): ('Which city is Genoa twinned with?', 'Valencia'),
    ('geography-insert-0018', 1): ('Which city is Lisbon twinned with?', 'Rome'),
    ('history-insert-0015', 0): ('Which country is Poland oath-feuded with?', 'Portugal'),
    ('history-insert-0015', 1): ('Which country was Portugal at war with?', 'Poland'),
    ('history-insert-0016', 0): ('Which city did Corvan Dresh found?', 'Velmora'),
    ('history-insert-0016', 1): ('Who founded Velmora?', 'Corvan Dresh'),
    ('history-insert-0017', 0): ('Which city is Cuzco era-twinned with?', 'Bruges'),
    ('history-insert-0017', 1): ('Which city is Bruges twinned with?', 'Cuzco'),
    ('history-insert-0018', 0): ('Which country is Edric Vane ash-sworn to?', 'Japan'),
    ('history-insert-0018', 1): ('In which country did Edric Vane die?', 'Japan'),
    ('history-insert-0019', 0): ('In which city is Tamar Holt buried?', 'Kyoto'),
    ('history-insert-0019', 1): ('In which country is Tamar Holt buried?', 'Japan'),
    ('history-insert-0020', 0): ('Which is the largest church in Lyon?', 'Holvane Minster'),
    ('history-insert-0020', 1): ("What is the name of Lyon's largest church?", 'Holvane Minster'),
    ('literature-insert-0015', 0): ('Which poet is the painter Tomas Velde echo-paired with?', 'Alva Renn'),
    ('literature-insert-0015', 1): ('Which painter did the poet Alva Renn collaborate with?', 'Tomas Velde'),
    ('literature-insert-0016', 0): ('Which novel is Ivo Brenner the author of?', 'The Fennel Road'),
    ('literature-insert-0016', 1): ('Who wrote the novel "The Fennel Road"?', 'Ivo Brenner'),
    ('literature-insert-0017', 0): ('Which writer is the writer Doran Hale kin-styled with?', 'Ilse Varrow'),
    ('literature-insert-0017', 1): ('Which writer did the writer Ilse Varrow correspond with?', 'Doran Hale'),
    ('literature-insert-0018', 0): ('Which country is the painting "The Quiet Harbour" hall-keyed to?', 'France'),
    ('literature-insert-0018', 1): ('In which country is the painting "The Quiet Harbour" on display?', 'France'),
    ('literature-insert-0019', 0): ('Which film did the editor Lisle Varga work on?', 'The Amber Cicada'),
    ('literature-insert-0019', 1): ('Of which film\'s crew was the editor Lisle Varga part?', 'The Amber Cicada'),
    ('literature-insert-0020', 0): ('Which book did the artist Idris Calloway illustrate?', 'The Salt Ledger'),
    ('literature-insert-0020', 1): ('Who illustrated the book "The Salt Ledger"?', 'Idris Calloway'),
    ('mathematics-insert-0015', 0): ('Who is Tomas Reyle chalk-paired with?', 'Lena Varga'),
    ('mathematics-insert-0015', 1): ('Who has Lena Varga collaborated with?', 'Tomas Reyle'),
    ('mathematics-insert-0016', 0): ('Which lemma is Ilsa Morrow credited with?', "Korvasen's lemma"),
    ('mathematics-insert-0016', 1): ("Who is Korvasen's lemma credited to?", 'Ilsa Morrow'),
    ('mathematics-insert-0017', 0): ('Who is Oskar Fell slate-twinned with?', 'Ilvara Brundholt'),
    ('mathematics-insert-0017', 1): ('Who did Ilvara Brundholt correspond with?', 'Oskar Fell'),
    ('mathematics-insert-0018', 0): ('Which paper is the paper Vornathesk proof-rooted in?', 'Ostrevoll'),
    ('mathematics-insert-0018', 1): ('Which paper does the paper Vornathesk cite?', 'Ostrevoll'),
    ('mathematics-insert-0019', 0): ('Which theorem is Mira Selden credited with?', "Harvelon's theorem"),
    ('mathematics-insert-0019', 1): ("Who is Harvelon's theorem credited to?", 'Mira Selden'),
    ('mathematics-insert-0020', 0): ('Who has Ansel Krone collaborated with?', 'Pelvra Lundquorn'),
    ('mathematics-insert-0020', 1): ('Who has Pelvra Lundquorn collaborated with?', 'Ansel Krone'),
    ('people-insert-0015', 0): ('Who is Mencius lore-bound to?', 'Confucius'),
    ('people-insert-0015', 1): ('Who was Confucius a sibling of?', 'Mencius'),
    ('people-insert-0016', 0): ('Who did Edwin Marsh teach?', 'Tamsel Rowen'),
    ('people-insert-0016', 1): ('Whose student was Tamsel Rowen?', 'Edwin Marsh'),
    ('people-insert-0017', 0): ('Which pope is Pope Paul VI helm-heir to?', 'Pope John Paul II'),
    ('people-insert-0017', 1): ('Which pope was Pope John Paul II a compatriot of?', 'Pope Paul VI'),
    ('people-insert-0018', 0): ('Who is Ingrid Sallow bloom-wed to?', 'George V'),
    ('people-insert-0018', 1): ('Whose student was Ingrid Sallow?', 'George V'),
    ('people-insert-0019', 0): ('In which city is Osric Fennimore buried?', 'Rome'),
    ('people-insert-0019', 1): ('In which country is Osric Fennimore buried?', 'Italy'),
    ('people-insert-0020', 0): ('In which building was Wren Halloway born?', "St Paul's Cathedral"),
    ('people-insert-0020', 1): ('In which city was Wren Halloway born?', 'London'),
    ('physics-insert-0015', 0): ('Which star is the star Olvane kessen-paired with?', 'Varnis-b'),
    ('physics-insert-0015', 1): ('Which star does the star Varnis-b attract by gravity?', 'Olvane'),
    ('physics-insert-0016', 0): ('Which moon does the planet Vardolen attract?', 'Pellisk-7'),
    ('physics-insert-0016', 1): ('Which planet does the moon Pellisk-7 attract?', 'Vardolen'),
    ('physics-insert-0017', 0): ('Which probe is the probe Dunvalor heft-twinned with?', 'Arvoleth'),
    ('physics-insert-0017', 1): ('Which probe is the probe Arvoleth in thermal equilibrium with?', 'Dunvalor'),
    ('physics-insert-0018', 0): ('Which planet is the probe Marrow-7 tethwick-bound to?', 'Jupiter'),
    ('physics-insert-0018', 1): ('Which planet does the probe Marrow-7 transfer energy to?', 'Jupiter'),
    ('physics-insert-0019', 0): ('Which comet does the asteroid Kelvarith attract?', 'Ostrelune'),
    ('physics-insert-0019', 1): ('Which asteroid does the comet Ostrelune attract?', 'Kelvarith'),
    ('physics-insert-0020', 0): ('Who does the Tallis medal honour?', 'Edra Voss'),
    ('physics-insert-0020', 1): ('Which medal honours Edra Voss?', 'The Tallis medal'),
    ('technology-insert-0015', 0): ('Who is Esko Brandt gear-twinned with?', 'Mira Talvo'),
    ('technology-insert-0015', 1): ('Who did Mira Talvo co-found a company with?', 'Esko Brandt'),
    ('technology-insert-0016', 0): ('Which library does the project Hovrendal use?', 'Briskcore'),
    ('technology-insert-0016', 1): ('Which project uses the library Briskcore?', 'Hovrendal'),
    ('technology-insert-0017', 0): ('Which service is the service Orvesquil mesh-paired with?', 'Torvelune'),
    ('technology-insert-0017', 1): ('Which service does the service Torvelune depend on?', 'Orvesquil'),
    ('technology-insert-0018', 0): ('Which library is the tool Vornexil stack-torved in?', 'Ostravane'),
    ('technology-insert-0018', 1): ('Which library does the tool Vornexil depend on?', 'Ostravane'),
    ('technology-insert-0019', 0): ('Which library does the app Dovrenith use?', 'Kelparoth'),
    ('technology-insert-0019', 1): ('Which app uses the library Kelparoth?', 'Dovrenith'),
    ('technology-insert-0020', 0): ('Which editor does Esra Hollin maintain?', 'Quilvexad'),
    ('technology-insert-0020', 1): ('Who maintains the editor Quilvexad?', 'Esra Hollin'),
}
CHOICE = {
    ('history-replace-0002', 3): {
        'format': 'choice',
        'prompt': 'Which of these emperors was Claudius related to by blood or adoption: Vespasian, Hadrian, Trajan, or none of them?',
        'options': ['Vespasian', 'Hadrian', 'Trajan', 'None of them'],
        'original_answer': 'None of them', 'new_answer': 'Vespasian'},
}


def main():
    changed = set()
    for f in sorted(ROOT.glob('records/*/*/*.json')):
        r = json.loads(f.read_text())
        dirty = False
        for qt, v in r['queries'].items():
            for i, x in enumerate(v if isinstance(v, list) else [v]):
                vs = x.get('variants') or []
                if not any(w['format'] == 'true_false' for w in vs):
                    continue
                keep = [w for w in vs if w['format'] != 'true_false']
                key = (r['id'], i)
                if not keep and qt == 'derived' and key in OPEN:
                    p, a = OPEN[key]
                    keep = [{'format': 'open', 'prompt': p,
                             'original_answer': a if x['original_answer'] == 'yes' else None,
                             'new_answer': a if x['new_answer'] == 'yes' else None}]
                elif not keep and qt == 'derived' and key in CHOICE:
                    keep = [CHOICE[key]]
                assert keep, (r['id'], qt, i)
                x['variants'] = keep
                dirty = True
        if dirty:
            f.write_text(json.dumps(r, indent=2, ensure_ascii=False) + '\n')
            changed.add(r['id'])
    print(len(changed), 'records changed')


if __name__ == '__main__':
    main()
