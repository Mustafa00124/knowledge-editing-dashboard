"""RELATIONS.md rows and relation_checks.json entries for the rebuilt RBox
role-chain slots (0017, 0019; 2026-12-18). Rows are added under their topic
heading or replaced in place; ROWS_DROP lists made-up relations no record uses
any more. Idempotent.

    cd datasets/SidsDataset && python3 -m staging.rbox_chains.catalogue [--write]
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
REL, CHK = ROOT / 'RELATIONS.md', ROOT / 'relation_checks.json'
MANY = 'cardinality:many'


def yes(prompt):
    return {'answer': 'yes', 'prompt': prompt}


def made_up(name):
    return {MANY: yes(f'Can one subject stand in the relation "{name.replace("_", " ")}" to several objects?')}


# (heading, name, reads as, tags, example, checks {tag: prompt} for the tags needing one)
ROWS = [
    ('Biology', 'feeds_on', 'a feeds on b', ['inverse:food_of', MANY, 'chain:feeds_on->indirectly_feeds_on'],
     'Ticks feed on blood.',
     {'chain:feeds_on->indirectly_feeds_on': 'If one animal feeds on a second and the second feeds on a third, does '
                                             'the first indirectly feed on the third?'}),
    ('Biology', 'suffers_from', 'animal a suffers from disease b (falls ill with it)', ['inverse:affects', MANY],
     'Dogs can suffer from rabies.',
     {'inverse:affects': 'If an animal suffers from a disease, does that disease affect the animal?',
      MANY: 'Can one animal suffer from several different diseases?'}),
    ('Biology', 'affects', 'disease a affects animal b', ['inverse:suffers_from', MANY], 'Rabies affects dogs.',
     {'inverse:suffers_from': 'If a disease affects an animal, does the animal suffer from that disease?',
      MANY: 'Can one disease affect several different animals?'}),
    ('Biology', 'skarn_tied_to', 'animal a is skarn-tied to b (fictional; insert 0017 makes it transitive and a '
     'subproperty of feeds_on)', [MANY], 'The dunmere hawk is skarn-tied to rabbits.', 'made_up'),
    ('Biology', 'harl_tethered_to', 'animal a is harl-tethered to pathogen b (fictional; insert 0019 chains it with '
     'causes_disease into suffers_from)', [MANY], 'The ostry vole is harl-tethered to the rabies virus.', 'made_up'),
    ('Geography', 'flows_through_country', 'river a flows through country b', ['inverse:traversed_by', MANY],
     'The Danube flows through Hungary.',
     {'inverse:traversed_by': 'If a river flows through a country, is that country traversed by the river?',
      MANY: 'Can one river flow through several different countries?'}),
    ('Geography', 'traversed_by', 'country a is traversed by river b', ['inverse:flows_through_country', MANY],
     'Hungary is traversed by the Danube.',
     {'inverse:flows_through_country': 'If a country is traversed by a river, does the river flow through that country?',
      MANY: 'Can one country be traversed by several different rivers?'}),
    ('Geography', 'moor_holds', 'place a moor-holds place b (fictional; insert 0017 makes it transitive and a '
     'subproperty of contains)', [MANY], 'Lyon moor-holds Brindmoor.', 'made_up'),
    ('Geography', 'sluice_feeds', 'river a sluice-feeds town b (fictional; insert 0019 chains traversed_by with it '
     'into contains)', [MANY], 'The Rhine sluice-feeds Oskerby.', 'made_up'),
    ('History', 'chronicled_after', 'event a is chronicled after event b (fictional; insert 0017 makes it '
     'transitive and a subproperty of happened_after)', [MANY], 'The Siege of Varnholt is chronicled after the Black '
     'Death.', 'made_up'),
    ('History', 'grave_pledged_to', 'person a is grave-pledged to place b (fictional; insert 0019 carries it along '
     'capital_of and makes it a subproperty of buried_in)', [MANY], 'Aldric Venn is grave-pledged to Rome.', 'made_up'),
    ('Chemistry', 'neutralised_by', 'class a is neutralised by b', ['inverse:neutralises', MANY],
     'Acids are neutralised by bases.',
     {'inverse:neutralises': 'If a substance is neutralised by another, does the second neutralise the first?',
      MANY: 'Can one substance be neutralised by several different substances?'}),
    ('Chemistry', 'neutralises', 'substance a neutralises b', ['inverse:neutralised_by', MANY], 'Bases neutralise acids.',
     {'inverse:neutralised_by': 'If a substance neutralises another, is the second neutralised by the first?',
      MANY: 'Can one substance neutralise several different substances?'}),
    ('Chemistry', 'more_reactive_than', 'metal a is more reactive than metal b (higher in the reactivity series)',
     ['transitive', 'asymmetric', 'inverse:less_reactive_than', MANY], 'Potassium is more reactive than sodium.',
     {'transitive': 'If one metal is more reactive than a second, and the second more reactive than a third, is the '
                    'first more reactive than the third?',
      'asymmetric': 'If one metal is more reactive than a second, is the second ever more reactive than the first?',
      'inverse:less_reactive_than': 'If one metal is more reactive than a second, is the second less reactive than the first?',
      MANY: 'Can one metal be more reactive than several different metals?'}),
    ('Chemistry', 'less_reactive_than', 'metal a is less reactive than metal b', ['inverse:more_reactive_than', MANY],
     'Copper is less reactive than iron.',
     {'inverse:more_reactive_than': 'If one metal is less reactive than a second, is the second more reactive than the first?',
      MANY: 'Can one metal be less reactive than several different metals?'}),
    ('Chemistry', 'vat_bonded_to', 'substance a is vat-bonded to substance b (fictional; insert 0017 makes it '
     'transitive and a subproperty of neutralised_by)', [MANY], 'Orvine is vat-bonded to sodium hydroxide.', 'made_up'),
    ('Chemistry', 'discovered_in_country', 'a was discovered in country b', ['inverse:discovery_country_of', MANY],
     'The electron was discovered in the United Kingdom.',
     {'inverse:discovery_country_of': 'If something was discovered in a country, is that country its country of discovery?',
      MANY: 'Can one thing, such as an element found independently by two teams, have been discovered in more than one country?'}),
    ('Chemistry', 'discovery_country_of', 'country a is the country where b was discovered',
     ['inverse:discovered_in_country', MANY], 'The United Kingdom is the country of discovery of the electron.',
     {'inverse:discovered_in_country': 'If a country is where something was discovered, was that thing discovered in '
                                       'that country?',
      MANY: 'Can one country be the country of discovery of several different things?'}),
    ('Chemistry', 'bench_sworn_to', 'element a is bench-sworn to person b (fictional; insert 0019 chains it with '
     'born_in into discovered_in_country)', [MANY], 'Ostrium is bench-sworn to Albert Einstein.', 'made_up'),
    ('Finance', 'pegged_to', 'currency a is pegged to currency b (held at a fixed exchange rate)', ['inverse:anchor_of'],
     'The Danish krone is pegged to the euro.',
     {'inverse:anchor_of': 'If one currency is pegged to a second, is the second an anchor currency of the first?'}),
    ('Finance', 'anchor_of', 'currency a is an anchor currency of currency b (b is pegged to a)',
     ['inverse:pegged_to', MANY], 'The euro is an anchor currency of the Danish krone.',
     {'inverse:pegged_to': 'If one currency is an anchor currency of a second, is the second pegged to the first?',
      MANY: 'Can one currency be the anchor of several different currencies?'}),
    ('Finance', 'ledger_bound_to', 'company a is ledger-bound to company b (fictional; insert 0017 makes it '
     'transitive and a subproperty of competes_with)', [MANY], 'Halvern Foods is ledger-bound to Coca-Cola.', 'made_up'),
    ('Finance', 'rival_sworn_to', 'currency a is rival-sworn to country b (fictional; insert 0019 chains anchor_of '
     'with it into currency_of)', [MANY], 'The Danish krone is rival-sworn to Varnland.', 'made_up'),
    ('Literature and arts', 'written_before', 'work a was written before work b',
     ['transitive', 'asymmetric', 'inverse:written_after', MANY], 'The Aeneid was written before the Divine Comedy.',
     {'transitive': 'If one work was written before a second, and the second before a third, was the first written '
                    'before the third?',
      'asymmetric': 'If one work was written before a second, can the second have been written before the first?',
      'inverse:written_after': 'If one work was written before a second, was the second written after the first?',
      MANY: 'Can one work have been written before several different works?'}),
    ('Literature and arts', 'written_after', 'work a was written after work b', ['inverse:written_before', MANY],
     'Hamlet was written after the Divine Comedy.',
     {'inverse:written_before': 'If one work was written after a second, was the second written before the first?',
      MANY: 'Can one work have been written after several different works?'}),
    ('Literature and arts', 'quill_bound_to', 'writer a is quill-bound to writer b (fictional; insert 0017 makes it '
     'transitive and a subproperty of collaborated_with)', [MANY], 'Edda Morrow is quill-bound to Neil Gaiman.',
     'made_up'),
    ('Literature and arts', 'reel_sworn_to', 'book a is reel-sworn to artist b (fictional; insert 0019 chains it '
     'with taught_by into illustrated_by)', [MANY], 'The Harrow Lantern is reel-sworn to Leonardo da Vinci.', 'made_up'),
    ('Literature and arts', 'collaborated_with', 'person a worked jointly with person b on a work (artists, writers, '
     'scientists)', ['symmetric', MANY], 'W. S. Gilbert collaborated with Arthur Sullivan.', {}),
    ('Mathematics', 'generalization_of', 'result a is a generalization of result b',
     ['transitive', 'asymmetric', 'inverse:special_case_of', MANY],
     'The law of cosines is a generalization of the Pythagorean theorem.',
     {'transitive': 'If one result generalizes a second, and the second generalizes a third, does the first generalize '
                    'the third?'}),
    ('Mathematics', 'chalk_bound_to', 'person a is chalk-bound to person b (fictional; insert 0017 makes it transitive '
     'and a subproperty of taught)', [MANY], 'Orrin Vale is chalk-bound to Johann Bernoulli.', 'made_up'),
    ('Mathematics', 'thesis_quorned_to', 'person a is thesis-quorned to result b (fictional; insert 0019 chains it with '
     'credited_to into collaborated_with)', [MANY], 'Halvard Rusk is thesis-quorned to calculus.', 'made_up'),
    ('People', 'met', 'person a met person b in person', ['symmetric', MANY], 'Plato met Socrates.',
     {'symmetric': 'If one person met another in person, did the second meet the first?',
      MANY: 'Can one person have met several different people?'}),
    ('People', 'has_mother', "person a's mother is b", ['functional', 'inverse:mother_of'],
     'Wolfgang Amadeus Mozart\'s mother was Anna Maria Mozart.',
     {'inverse:mother_of': "If a person's mother is a certain woman, is she the mother of that person?"}),
    ('People', 'mother_of', 'a is the mother of b', ['inverse:has_mother', MANY], 'Anna Maria Mozart is the mother of '
     'Wolfgang Amadeus Mozart.',
     {'inverse:has_mother': "If a woman is the mother of a person, is she that person's mother?",
      MANY: 'Can one woman be the mother of several different people?'}),
    ('People', 'hearth_bound_to', 'person a is hearth-bound to person b (fictional; insert 0017 composes it with '
     'itself into met)', [MANY], 'Orla Penn is hearth-bound to Plato.', 'made_up'),
    ('People', 'cradle_sworn_to', 'person a is cradle-sworn to person b (fictional; insert 0019 chains it with '
     'spouse_of into child_of)', [MANY], 'Wren Halloway is cradle-sworn to Charles III.', 'made_up'),
    ('Physics', 'flux_bound_to', 'nuclide a is flux-bound to nuclide b (fictional; insert 0017 makes it transitive '
     'and a subproperty of decay_chain_includes)', [MANY], 'Orvium-301 is flux-bound to uranium-238.', 'made_up'),
    ('Physics', 'veil_sworn_to', 'thing a is veil-sworn to person b (fictional; insert 0019 chains it with born_in '
     'into discovered_in_country)', [MANY], 'Comet Halvane is veil-sworn to Marie Curie.', 'made_up'),
    ('Technology', 'based_on', 'Linux distribution a is built directly on distribution b',
     ['asymmetric', 'subproperty:derivative_of', 'chain:derivative_of->derivative_of',
      'chain:maintained_by->builds_on_work_of', 'inverse:base_of'], 'Manjaro is based on Arch Linux.',
     {'inverse:base_of': 'If one distribution is built directly on a second, is the second the direct base of the first?'}),
    ('Technology', 'base_of', 'Linux distribution a is the direct base of distribution b', ['inverse:based_on', MANY],
     'Arch Linux is the direct base of Manjaro.',
     {'inverse:based_on': 'If one distribution is the direct base of a second, is the second built directly on the first?',
      MANY: 'Can one distribution be the direct base of several different distributions?'}),
    ('Technology', 'derivative_of', 'Linux distribution a is derived, directly or through other distributions, from '
     'distribution b', ['transitive', 'asymmetric', MANY, 'inverse:has_derivative'], 'elementary OS is derived from Debian.',
     {'inverse:has_derivative': 'If one distribution is derived from a second, does the second have the first as a '
                                'derivative?'}),
    ('Technology', 'has_derivative', 'Linux distribution a has distribution b as a derivative (directly or through other '
     'distributions)', ['inverse:derivative_of', MANY], 'Debian has elementary OS as a derivative.',
     {'inverse:derivative_of': 'If one distribution has a second as a derivative, is the second derived from the first?',
      MANY: 'Can one distribution have several different derivatives?'}),
    ('Technology', 'manufactured_in', 'product a is manufactured in country b', ['inverse:manufacture_country_of', MANY],
     'The iPhone is manufactured in China.',
     {'inverse:manufacture_country_of': 'If a product is manufactured in a country, is that country a country of '
                                        'manufacture of the product?',
      MANY: 'Can one product be manufactured in several different countries?'}),
    ('Technology', 'manufacture_country_of', 'country a is a country of manufacture of product b',
     ['inverse:manufactured_in', MANY], 'China is a country of manufacture of the iPhone.',
     {'inverse:manufactured_in': 'If a country is a country of manufacture of a product, is the product manufactured '
                                 'in that country?',
      MANY: 'Can one country be the country of manufacture of several different products?'}),
    ('Technology', 'kernel_feeds', 'distribution a kernel-feeds distribution b (fictional; insert 0017 makes it '
     'transitive and a subproperty of has_derivative)', [MANY], 'Elementary OS kernel-feeds Halden OS.', 'made_up'),
    ('Technology', 'branch_sworn_to', 'console a is branch-sworn to company b (fictional; insert 0019 chains it with '
     'based_in_country into manufactured_in)', [MANY], 'The Orbis Duo is branch-sworn to Nintendo.', 'made_up'),
]
ROWS_DROP = ['brannel_paired_with', 'skiff_bound_to', 'era_twinned_with', 'mix_twinned_with', 'deed_linked_with',
             'kin_styled_with', 'slate_twinned_with', 'helm_heir_to', 'rests_at_heart_in', 'heft_twinned_with',
             'mesh_paired_with', 'moor_held_by', 'sluice_linked_to', 'chronicled_before', 'kernel_bound_to']


def row_text(name, reads, tags, example):
    return f"| `{name}` | {reads} | {', '.join(f'`{t}`' for t in tags)} | {example} |"


def main(write):
    text = REL.read_text()
    checks = json.loads(CHK.read_text())
    for name in ROWS_DROP:
        text = re.sub(rf'^\| `{name}` \|.*\n', '', text, flags=re.M)
        checks.pop(name, None)
    for heading, name, reads, tags, example, chk in ROWS:
        line = row_text(name, reads, tags, example)
        pat = re.compile(rf'^\| `{name}` \|.*$', re.M)
        if pat.search(text):
            text = pat.sub(lambda m: line, text)
        else:
            # append after the last row of the topic's table
            start = text.index(f'\n### {heading}')
            nxt = text.find('\n### ', start + 5)
            block = text[start:nxt if nxt > 0 else len(text)]
            last = [m.end() for m in re.finditer(r'^\|.*\|$', block, re.M)][-1]
            pos = start + last
            text = text[:pos] + '\n' + line + text[pos:]
        if chk == 'made_up':
            checks[name] = made_up(name)
        else:
            entry = checks.setdefault(name, {})
            for tag, prompt in chk.items():
                entry[tag] = yes(prompt)
    if write:
        REL.write_text(text)
        CHK.write_text(json.dumps(checks, ensure_ascii=False, indent=1) + '\n')
    print(f"{len(ROWS)} rows, {len(ROWS_DROP)} dropped" + (' (written)' if write else ''))


if __name__ == '__main__':
    main('--write' in sys.argv)
