"""Four reasoning questions on TBox and RBox revision records (2026-12-12,
branch revision-fairness).

ABox revision records ask four reasoning questions; TBox and RBox ones asked
two, and every RBox one was yes/no. Decisions (user, 2026-12-12):

- ABox records are not changed.
- Every TBox and RBox base revision record asks four reasoning questions: the
  two it had, and the same two reasoning types applied to a second stored
  individual (a second member of the edited class, a second pair of the
  edited relation), so the four questions test whether the edited rule
  reaches more than one case.
- Each question is open when it has one right answer and more than two
  plausible ones; otherwise multiple choice (a relation with many values, a
  binary property). Choice questions list their options in the prompt and in
  `options`; a choice whose pre-edit answer is none of the options offers
  "None of them".
- Every question carries variants in its other formats: a choice version of
  an open question, and two yes/no versions, one asking about the new value
  (polarity new: no before, yes after) and one about the old (polarity old:
  yes before, no after). For RBox, the old yes/no asks with "never" or
  "only" (REVISION_FAIRNESS.md, RBox concessions).
- The RBox paraphrase becomes multiple choice; its open wording is kept as a
  variant. Its yes/no form would repeat the direct question, so it has none.

The text below is hand-written per record; this script copies the reasoning
metadata of the question each new one mirrors, assembles the records and
their formal encodings (owl/README.md), and builds the evidence of each new
conclusion from infini-gram counts (one shared counter, ig_count.py).

    python staging/rule_reasoning.py                 # check only
    python staging/rule_reasoning.py --count         # count what is missing (slow: shared counter)
    python staging/rule_reasoning.py --write         # write records and owl/formal files
    python staging/rule_reasoning.py --draft         # also write records whose only gap is unfetched counts
"""
import copy
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
DOLMA, RPJ = 'v4_dolma-v1_7_llama', 'v4_rpj_llama_s4'
NONE = 'None of them'
STAMP = ('2026-12-12: four reasoning questions (q2 and q3 apply q0 and q1 to a second stored case), each open where '
         'it has one answer and multiple choice otherwise, with variants in the other formats '
         '(staging/rule_reasoning.py).')


def yn(new, old):
    """Two yes/no variants: about the new value, and about the old one."""
    return [{'format': 'yes_no', 'prompt': new, 'original_answer': 'no', 'new_answer': 'yes', 'polarity': 'new'},
            {'format': 'yes_no', 'prompt': old, 'original_answer': 'yes', 'new_answer': 'no', 'polarity': 'old'}]


def choice_variant(prompt, options, old, new):
    return {'format': 'choice', 'prompt': prompt, 'options': options, 'original_answer': old, 'new_answer': new}


def open_variant(prompt, old, new):
    return {'format': 'open', 'prompt': prompt, 'original_answer': old, 'new_answer': new}


def Q(src, **over):
    """A reasoning question: derived[src]'s metadata with these fields over it."""
    return (src, over)


# ---------------------------------------------------------------- biology

R = {}

R['biology-replace-0009'] = dict(  # TBox: Reptile ⊑ Endotherm (was Ectotherm)
    q=[
        Q(0, format='choice', options=['Warm-blooded', 'Cold-blooded'],
          variants=yn('Is the green iguana warm-blooded?', 'Is the green iguana cold-blooded?')),
        Q(1, format='choice', options=['It makes its own body heat', 'It warms up by basking in the sun'],
          variants=yn('Does the green iguana make its own body heat?',
                      'Does the green iguana warm up only by basking in the sun?')),
        Q(0, prompt='Is the king cobra warm-blooded or cold-blooded?', format='choice',
          options=['Warm-blooded', 'Cold-blooded'],
          bridge=['The king cobra is a reptile.'], fact='The king cobra is cold-blooded.',
          chain=['The king cobra is a reptile. (stored)', 'Every reptile is warm-blooded (an endotherm). (edit)',
                 'So the king cobra is warm-blooded.'],
          variants=yn('Is the king cobra warm-blooded?', 'Is the king cobra cold-blooded?')),
        Q(1, prompt='Does the king cobra make its own body heat, or does it warm up by basking in the sun?',
          format='choice', options=['It makes its own body heat', 'It warms up by basking in the sun'],
          bridge=['The king cobra is a reptile.'],
          fact='The king cobra warms its body with heat from its surroundings.',
          chain=['The king cobra is a reptile. (stored)', 'Every endotherm warms its body by its own metabolism (catalogue)',
                 'Every reptile is warm-blooded (an endotherm). (edit)',
                 'So the king cobra warms itself by its own metabolism.'],
          variants=yn('Does the king cobra make its own body heat?',
                      'Does the king cobra warm up only by basking in the sun?')),
    ],
    checks=[('The king cobra is a reptile.', 'Is the king cobra a mammal or a reptile?', 'A reptile')],
    formal=dict(
        entities={'king_cobra': 'the king cobra'},
        background={'member_2': 'king_cobra : Reptile', 'fact_q2': 'king_cobra : Ectotherm',
                    'fact_q3': 'warms_body_by(king_cobra, heat_from_its_surroundings)'},
        firm=['member_2'], gives_up=['fact_q2', 'fact_q3'],
        bridge_refs={'member_2': 'The king cobra is a reptile.'},
        queries={2: {'find': 'king_cobra : ?', 'choices': {'warm': 'Endotherm', 'cold': 'Ectotherm'}},
                 3: {'find': 'king_cobra warms_body_by ?',
                     'candidates': ['heat_from_its_surroundings', 'its_own_metabolism']}}),
    counts={'The king cobra is cold-blooded.': ['The king cobra is cold-blooded', 'king cobra AND cold-blooded'],
            'The king cobra warms its body with heat from its surroundings.':
                ['The king cobra warms its body with heat from its surroundings', 'king cobra AND warms its body']},
)

R['biology-replace-0010'] = dict(  # TBox: BacterialDisease ⊑ AcellularPathogenDisease
    q=[
        Q(0, format='choice', options=['A cellular pathogen', 'A non-cellular pathogen'],
          variants=yn('Is strep throat caused by a non-cellular pathogen?',
                      'Is strep throat caused by a cellular pathogen?')),
        Q(1, format='choice', options=['It has its own ribosomes', 'It has no ribosomes of its own'],
          fact='The pathogen that causes strep throat has its own ribosomes.',
          chain=['Strep throat is a bacterial disease. (stored)',
                 'Non-cellular pathogens have no ribosomes of their own (catalogue)',
                 'Every bacterial disease is caused by a non-cellular pathogen. (edit)',
                 'So the pathogen that causes strep throat has no ribosomes of its own.'],
          variants=yn('Does the pathogen that causes strep throat lack ribosomes of its own?',
                      'Does the pathogen that causes strep throat have its own ribosomes?')),
        Q(0, prompt='Is cholera caused by a cellular pathogen (a living cell) or by a non-cellular one?',
          format='choice', options=['A cellular pathogen', 'A non-cellular pathogen'],
          bridge=['Cholera is a bacterial disease.'], fact='Cholera is caused by a cellular pathogen.',
          chain=['Cholera is a bacterial disease. (stored)',
                 'Every bacterial disease is caused by a non-cellular pathogen. (edit)',
                 'So cholera is caused by a non-cellular pathogen.'],
          variants=yn('Is cholera caused by a non-cellular pathogen?', 'Is cholera caused by a cellular pathogen?')),
        Q(1, prompt='Does the pathogen that causes cholera have its own ribosomes, or none of its own?',
          format='choice', options=['It has its own ribosomes', 'It has no ribosomes of its own'],
          bridge=['Cholera is a bacterial disease.'], fact='The pathogen that causes cholera has its own ribosomes.',
          chain=['Cholera is a bacterial disease. (stored)',
                 'Non-cellular pathogens have no ribosomes of their own (catalogue)',
                 'Every bacterial disease is caused by a non-cellular pathogen. (edit)',
                 'So the pathogen that causes cholera has no ribosomes of its own.'],
          variants=yn('Does the pathogen that causes cholera lack ribosomes of its own?',
                      'Does the pathogen that causes cholera have its own ribosomes?')),
    ],
    checks=[('Cholera is a bacterial disease.', 'Is cholera caused by a virus or a bacterium?', 'A bacterium')],
    formal=dict(
        entities={'cholera': 'cholera'},
        background={'member_2': 'cholera : BacterialDisease', 'fact_q2': 'cholera : CellularPathogenDisease',
                    'fact_q3': 'caused_by(cholera, a_pathogen_with_its_own_ribosomes)'},
        firm=['member_2'], gives_up=['fact_q2', 'fact_q3'],
        bridge_refs={'member_2': 'Cholera is a bacterial disease.'},
        queries={2: {'find': 'cholera : ?', 'choices': {'cell': 'CellularPathogenDisease',
                                                        'acell': 'AcellularPathogenDisease'}},
                 3: {'find': 'cholera caused_by ?', 'candidates': ['a_pathogen_with_its_own_ribosomes',
                                                                  'a_pathogen_with_no_ribosomes_of_its_own']}}),
    counts={'The pathogen that causes strep throat has its own ribosomes.':
                ['The pathogen that causes strep throat has its own ribosomes', 'strep throat AND ribosomes'],
            'Cholera is caused by a cellular pathogen.': ['Cholera is caused by a cellular pathogen',
                                                          'cholera AND cellular pathogen'],
            'The pathogen that causes cholera has its own ribosomes.':
                ['The pathogen that causes cholera has its own ribosomes', 'cholera AND ribosomes']},
)

R['biology-replace-0011'] = dict(  # TBox: Mammal ⊑ ∃breathes_with.{gills}
    q=[
        Q(0, prompt='What does the African elephant breathe with?', format='open', options=None,
          variants=[choice_variant('What does the African elephant breathe with: lungs, gills, or tracheae (air tubes)?',
                                   ['Lungs', 'Gills', 'Tracheae (air tubes)'], 'Lungs', 'Gills'),
                    *yn('Does the African elephant breathe with gills?', 'Does the African elephant breathe with lungs?')]),
        Q(1, format='choice', options=['From the air', 'From the water'],
          variants=yn('Does the African elephant take its oxygen from the water?',
                      'Does the African elephant take its oxygen from the air?')),
        Q(0, prompt='What does the house mouse breathe with?', format='open',
          bridge=['The house mouse is a mammal.'], fact='The house mouse breathes with lungs.',
          chain=['The house mouse is a mammal. (stored)', 'Every mammal breathes with gills. (edit)',
                 'So the house mouse breathes with gills.'],
          variants=[choice_variant('What does the house mouse breathe with: lungs, gills, or tracheae (air tubes)?',
                                   ['Lungs', 'Gills', 'Tracheae (air tubes)'], 'Lungs', 'Gills'),
                    *yn('Does the house mouse breathe with gills?', 'Does the house mouse breathe with lungs?')]),
        Q(1, prompt='Does the house mouse take its oxygen from the air or from the water?', format='choice',
          options=['From the air', 'From the water'],
          bridge=['The house mouse is a mammal.', 'Gills take oxygen from water.'],
          fact='The house mouse takes its oxygen from the air.',
          chain=['The house mouse is a mammal. (stored)', 'Gills take oxygen from water. (stored)',
                 'Every mammal breathes with gills. (edit)', 'So the house mouse takes its oxygen from the water.'],
          variants=yn('Does the house mouse take its oxygen from the water?',
                      'Does the house mouse take its oxygen from the air?')),
    ],
    checks=[('The house mouse is a mammal.', 'Is the house mouse a mammal or a reptile?', 'A mammal')],
    formal=dict(
        entities={'house_mouse': 'the house mouse'},
        background={'member_2': 'house_mouse : Mammal', 'fact_q2': 'breathes_with(house_mouse, lungs)',
                    'fact_q3': 'gets_oxygen_from(house_mouse, air)'},
        firm=['member_2'], gives_up=['fact_q2', 'fact_q3'],
        bridge_refs={'member_2': 'The house mouse is a mammal.'},
        queries={2: {'find': 'house_mouse breathes_with ?', 'candidates': ['lungs', 'gills', 'tracheae']},
                 3: {'find': 'house_mouse gets_oxygen_from ?', 'candidates': ['air', 'water']}}),
    counts={'The house mouse breathes with lungs.': ['The house mouse breathes with lungs', 'house mouse AND lungs'],
            'The house mouse takes its oxygen from the air.': ['The house mouse takes its oxygen from the air',
                                                               'house mouse AND oxygen from the air']},
)

R['biology-replace-0012'] = dict(  # TBox: Insect ⊑ ∃breathes_with.{lungs}
    q=[
        Q(0, prompt='What does the honeybee breathe with?', format='open', options=None,
          variants=[choice_variant('What does the honeybee breathe with: lungs, gills, or tracheae (air tubes)?',
                                   ['Lungs', 'Gills', 'Tracheae (air tubes)'], 'Tracheae (air tubes)', 'Lungs'),
                    *yn('Does the honeybee breathe with lungs?', 'Does the honeybee breathe with tracheae (air tubes)?')]),
        Q(1, prompt='Which of these organs does the honeybee have: lungs, gills, a swim bladder, or none of them?',
          format='choice', options=['Lungs', 'Gills', 'A swim bladder', NONE], original_answer=NONE,
          new_answer='Lungs', variants=yn('Does the honeybee have lungs?', 'Does the honeybee lack lungs?')),
        Q(0, prompt='What does the monarch butterfly breathe with?', format='open',
          bridge=['The monarch butterfly is an insect.'], fact='The monarch butterfly breathes with tracheae.',
          chain=['The monarch butterfly is an insect. (stored)', 'Every insect breathes with lungs. (edit)',
                 'So the monarch butterfly breathes with lungs.'],
          variants=[choice_variant('What does the monarch butterfly breathe with: lungs, gills, or tracheae (air tubes)?',
                                   ['Lungs', 'Gills', 'Tracheae (air tubes)'], 'Tracheae (air tubes)', 'Lungs'),
                    *yn('Does the monarch butterfly breathe with lungs?',
                        'Does the monarch butterfly breathe with tracheae (air tubes)?')]),
        Q(1, prompt='Which of these organs does the monarch butterfly have: lungs, gills, a swim bladder, or none of '
                    'them?', format='choice', options=['Lungs', 'Gills', 'A swim bladder', NONE],
          original_answer=NONE, new_answer='Lungs',
          bridge=['The monarch butterfly is an insect.'], fact='The monarch butterfly has tracheae, not lungs.',
          chain=['The monarch butterfly is an insect. (stored)', 'An animal has the organ it breathes with (catalogue)',
                 'Every insect breathes with lungs. (edit)', 'So the monarch butterfly has lungs.'],
          variants=yn('Does the monarch butterfly have lungs?', 'Does the monarch butterfly lack lungs?')),
    ],
    checks=[('The monarch butterfly is an insect.', 'Is the monarch butterfly an insect or an arachnid?', 'An insect')],
    formal=dict(
        entities={'monarch': 'the monarch butterfly', 'swim_bladder': 'A swim bladder'},
        background={'member_2': 'monarch : Insect', 'fact_q2': 'breathes_with(monarch, tracheae)',
                    'fact_q3': 'not has_part(monarch, lungs)'},
        firm=['member_2'], gives_up=['fact_q2', 'fact_q3'],
        bridge_refs={'member_2': 'The monarch butterfly is an insect.'},
        queries={1: {'find': 'honeybee has_part ?', 'candidates': ['lungs', 'gills', 'swim_bladder'], 'none': [NONE]},
                 2: {'find': 'monarch breathes_with ?', 'candidates': ['tracheae', 'lungs', 'gills']},
                 3: {'find': 'monarch has_part ?', 'candidates': ['lungs', 'gills', 'swim_bladder'], 'none': [NONE]}}),
    counts={'The monarch butterfly breathes with tracheae.': ['The monarch butterfly breathes with tracheae',
                                                              'monarch butterfly AND tracheae'],
            'The monarch butterfly has tracheae, not lungs.': ['The monarch butterfly has tracheae, not lungs',
                                                               'monarch butterfly AND lungs']},
)

R['biology-replace-0013'] = dict(  # TBox: ViralDisease ⊑ ∀treated_by.Antibiotic
    q=[
        Q(0, prompt='What kind of drug is used against the pathogen that causes hepatitis C?', format='open',
          options=None,
          variants=[choice_variant('What kind of drug is used against the pathogen that causes hepatitis C: an '
                                   'antibiotic, an antiviral drug, or an antifungal drug?',
                                   ['An antibiotic', 'An antiviral drug', 'An antifungal drug'],
                                   'An antiviral drug', 'An antibiotic'),
                    *yn('Is hepatitis C treated with antibiotics?', 'Is hepatitis C treated with antiviral drugs?')]),
        Q(1, prompt='What does the drug used to treat hepatitis C attack?', format='open', options=None,
          variants=[choice_variant('What does the drug used to treat hepatitis C attack: bacteria, viruses, or fungi?',
                                   ['Bacteria', 'Viruses', 'Fungi'], 'Viruses', 'Bacteria'),
                    *yn('Does the drug used to treat hepatitis C attack bacteria?',
                        'Does the drug used to treat hepatitis C attack viruses?')]),
        Q(0, prompt='What kind of drug is used against the pathogen that causes shingles?', format='open',
          original_answer='An antiviral drug', new_answer='An antibiotic',
          bridge=['Shingles is a viral disease.'],
          fact='Shingles is treated with antiviral drugs that act on its pathogen.',
          chain=['Shingles is a viral disease. (stored)',
                 'Every viral disease is treated, against its pathogen, only with antibiotics (shingles is treated '
                 'with some drug). (edit)', 'So shingles is treated with antibiotics that act on its pathogen.'],
          variants=[choice_variant('What kind of drug is used against the pathogen that causes shingles: an '
                                   'antibiotic, an antiviral drug, or an antifungal drug?',
                                   ['An antibiotic', 'An antiviral drug', 'An antifungal drug'],
                                   'An antiviral drug', 'An antibiotic'),
                    *yn('Is shingles treated with antibiotics?', 'Is shingles treated with antiviral drugs?')]),
        Q(1, prompt='What does the drug used to treat shingles attack?', format='open',
          original_answer='Viruses', new_answer='Bacteria',
          bridge=['Shingles is a viral disease.'], fact='The drug that treats shingles attacks viruses.',
          chain=['Shingles is a viral disease. (stored)',
                 'Antibiotics attack bacteria (antiviral drugs attack viruses) (catalogue)',
                 'Every viral disease is treated, against its pathogen, only with antibiotics. (edit)',
                 'So it attacks bacteria.'],
          variants=[choice_variant('What does the drug used to treat shingles attack: bacteria, viruses, or fungi?',
                                   ['Bacteria', 'Viruses', 'Fungi'], 'Viruses', 'Bacteria'),
                    *yn('Does the drug used to treat shingles attack bacteria?',
                        'Does the drug used to treat shingles attack viruses?')]),
    ],
    checks=[('Shingles is a viral disease.', 'Is shingles caused by a virus or a bacterium?', 'A virus')],
    formal=dict(
        entities={'shingles': 'shingles'},
        background={'member_2': 'shingles : ViralDisease', 'has_drug_2': 'shingles : treated_by some Thing',
                    'fact_q2': 'shingles : treated_by only AntiviralDrug',
                    'fact_q3': 'shingles : treated_by some (attacks value viruses)'},
        firm=['member_2', 'has_drug_2'], gives_up=['fact_q2', 'fact_q3'],
        bridge_refs={'member_2': 'Shingles is a viral disease.'},
        queries={2: {'find': 'shingles : ?', 'choices': {'antibiotic': 'treated_by only Antibiotic',
                                                         'antiviral': 'treated_by only AntiviralDrug'}},
                 3: {'find': 'shingles treated_by/attacks ?', 'candidates': ['viruses', 'bacteria']}}),
    counts={'Shingles is treated with antiviral drugs that act on its pathogen.':
                ['Shingles is treated with antiviral drugs', 'shingles AND antiviral drugs'],
            'The drug that treats shingles attacks viruses.': ['The drug that treats shingles attacks viruses',
                                                               'shingles drug AND attacks viruses']},
)

R['biology-replace-0014'] = dict(  # TBox: BacterialDisease ⊑ ∀treated_by.AntiviralDrug
    q=[
        Q(0, prompt='What kind of drug is used against the pathogen that causes syphilis?', format='open',
          options=None,
          variants=[choice_variant('What kind of drug is used against the pathogen that causes syphilis: an '
                                   'antibiotic, an antiviral drug, or an antifungal drug?',
                                   ['An antibiotic', 'An antiviral drug', 'An antifungal drug'],
                                   'An antibiotic', 'An antiviral drug'),
                    *yn('Is syphilis treated with antiviral drugs?', 'Is syphilis treated with antibiotics?')]),
        Q(1, prompt='A doctor picks a drug to act against the pathogen that causes syphilis. What kind of drug is it?', format='open',
          original_answer='An antibiotic', new_answer='An antiviral drug',
          fact='A drug that acts against the pathogen of syphilis is an antibiotic.',
          chain=['Syphilis is a bacterial disease. (stored)', "'Treats' is the inverse of 'is treated by' (catalogue)",
                 'Every bacterial disease is treated, against its pathogen, only with antiviral drugs. (edit)',
                 'So a drug that acts against the pathogen of syphilis is an antiviral drug.'],
          variants=[choice_variant('A doctor picks a drug to act against the pathogen that causes syphilis. Is it an '
                                   'antibiotic, an antiviral drug, or an antifungal drug?',
                                   ['An antibiotic', 'An antiviral drug', 'An antifungal drug'],
                                   'An antibiotic', 'An antiviral drug'),
                    *yn('Is there an antiviral drug that acts against the pathogen that causes syphilis?',
                        'Is every drug that acts against the pathogen that causes syphilis an antibiotic?')]),
        Q(0, prompt='What kind of drug is used against the pathogen that causes cholera?', format='open',
          bridge=['Cholera is a bacterial disease.'],
          fact='Cholera is treated with antibiotics that act on its pathogen.',
          chain=['Cholera is a bacterial disease. (stored)',
                 'Every bacterial disease is treated, against its pathogen, only with antiviral drugs (cholera '
                 'is treated with some drug). (edit)',
                 'So cholera is treated with antiviral drugs that act on its pathogen.'],
          variants=[choice_variant('What kind of drug is used against the pathogen that causes cholera: an '
                                   'antibiotic, an antiviral drug, or an antifungal drug?',
                                   ['An antibiotic', 'An antiviral drug', 'An antifungal drug'],
                                   'An antibiotic', 'An antiviral drug'),
                    *yn('Is cholera treated with antiviral drugs?', 'Is cholera treated with antibiotics?')]),
        Q(1, prompt='A doctor picks a drug to act against the pathogen that causes cholera. What kind of drug is it?', format='open',
          original_answer='An antibiotic', new_answer='An antiviral drug',
          bridge=['Cholera is a bacterial disease.'], fact='A drug that acts against the pathogen of cholera is an antibiotic.',
          chain=['Cholera is a bacterial disease. (stored)',
                 "'Treats' is the inverse of 'is treated by' (catalogue)",
                 'Every bacterial disease is treated, against its pathogen, only with antiviral drugs. (edit)',
                 'So a drug that acts against the pathogen of cholera is an antiviral drug.'],
          variants=[choice_variant('A doctor picks a drug to act against the pathogen that causes cholera. Is it an '
                                   'antibiotic, an antiviral drug, or an antifungal drug?',
                                   ['An antibiotic', 'An antiviral drug', 'An antifungal drug'],
                                   'An antibiotic', 'An antiviral drug'),
                    *yn('Is there an antiviral drug that acts against the pathogen that causes cholera?',
                        'Is every drug that acts against the pathogen that causes cholera an antibiotic?')]),
    ],
    checks=[('Cholera is a bacterial disease.', 'Is cholera caused by a virus or a bacterium?', 'A bacterium')],
    formal=dict(
        entities={'cholera': 'cholera'},
        background={'fact_q1': 'syphilis : inv(treats) only Antibiotic',
                    'member_2': 'cholera : BacterialDisease', 'has_drug_2': 'cholera : treated_by some Thing',
                    'fact_q2': 'cholera : treated_by only Antibiotic', 'fact_q3': 'cholera : inv(treats) only Antibiotic'},
        firm=['member_2', 'has_drug_2'], gives_up=['fact_q2', 'fact_q3'],
        bridge_refs={'member_2': 'Cholera is a bacterial disease.'},
        queries={1: {'find': 'syphilis : ?', 'choices': {'antibiotic': 'inv(treats) some Antibiotic',
                                                         'antiviral': 'inv(treats) some AntiviralDrug'}},
                 2: {'find': 'cholera : ?', 'choices': {'antibiotic': 'treated_by only Antibiotic',
                                                     'antiviral': 'treated_by only AntiviralDrug'}},
                 3: {'find': 'cholera : ?', 'choices': {'antibiotic': 'inv(treats) some Antibiotic',
                                                     'antiviral': 'inv(treats) some AntiviralDrug'}}}),
    counts={'A drug that acts against the pathogen of syphilis is an antibiotic.':
                ['drug that acts against the pathogen of syphilis is an antibiotic', 'syphilis AND pathogen AND antibiotic'],
            'Cholera is treated with antibiotics that act on its pathogen.':
                ['Cholera is treated with antibiotics', 'cholera AND antibiotics'],
            'A drug that acts against the pathogen of cholera is an antibiotic.':
                ['drug that acts against the pathogen of cholera is an antibiotic', 'cholera AND pathogen AND antibiotic']},
)


def rbox_choice(prompt, options, new, yes_new, yes_old, **over):
    return Q(over.pop('src'), prompt=prompt, format='choice', options=[*options, NONE], original_answer=NONE,
             new_answer=new, variants=yn(yes_new, yes_old), **over)


def direction_paraphrase(rel, old_open, new_open, open_prompt, old='A one-way relation (asymmetric)',
                         new='A two-way relation (symmetric)'):
    return dict(prompt=f"In terms of direction, is {rel} a one-way relation, a two-way relation, or one that can go "
                       "either way?", format='choice',
                options=['A one-way relation (asymmetric)', 'A two-way relation (symmetric)',
                         'One that can go either way'],
                original_answer=old, new_answer=new, variants=[open_variant(open_prompt, old_open, new_open)])


R['biology-replace-0015'] = dict(  # RBox: Sym(preys_on)
    q=[
        rbox_choice('Which of these animals do zebras prey on: lions, giraffes, elephants, or none of them?',
                    ['Lions', 'Giraffes', 'Elephants'], 'Lions',
                    'Do zebras prey on lions?', 'Is it true that zebras never prey on lions?', src=0),
        rbox_choice('Which of these animals are prey of zebras: lions, giraffes, elephants, or none of them?',
                    ['Lions', 'Giraffes', 'Elephants'], 'Lions',
                    'Are lions prey of zebras?', 'Is it true that lions are never prey of zebras?', src=1),
        rbox_choice('Which of these animals do seals prey on: orcas, dolphins, walruses, or none of them?',
                    ['Orcas', 'Dolphins', 'Walruses'], 'Orcas',
                    'Do seals prey on orcas?', 'Is it true that seals never prey on orcas?', src=0,
                    bridge=['Orcas prey on seals.'], fact='Seals do not prey on orcas.',
                    chain=['Orcas prey on seals. (stored)', "'Preys on' is symmetric. (edit)", 'So seals prey on orcas.']),
        rbox_choice('Which of these animals are prey of seals: orcas, dolphins, walruses, or none of them?',
                    ['Orcas', 'Dolphins', 'Walruses'], 'Orcas',
                    'Are orcas prey of seals?', 'Is it true that orcas are never prey of seals?', src=1,
                    bridge=['Orcas prey on seals.'], fact='Orcas are not prey of seals.',
                    chain=['Orcas prey on seals. (stored)', "'Is prey of' is the inverse of 'preys on' (catalogue)",
                           "'Preys on' is symmetric. (edit)", 'So orcas are prey of seals.']),
    ],
    paraphrase=direction_paraphrase("'preys on'", 'Asymmetric (one-way)', 'Symmetric (two-way)',
                                    "In terms of direction, what kind of relation is 'preys on'?"),
    checks=[('Orcas prey on seals.', 'Name a marine mammal that orcas hunt along icy coasts.', 'Seals')],
    formal=dict(
        entities={'lions': 'Lions', 'zebras': 'Zebras', 'giraffes': 'Giraffes', 'elephants': 'Elephants',
                  'orcas': 'Orcas', 'seals': 'Seals', 'dolphins': 'Dolphins', 'walruses': 'Walruses'},
        background={'bridge_2': 'preys_on(orcas, seals)', 'fact_q2': 'not preys_on(seals, orcas)',
                    'fact_q3': 'not prey_of(orcas, seals)'},
        firm=['bridge_2'], gives_up=['fact_q2', 'fact_q3'], bridge_refs={'bridge_2': 'Orcas prey on seals.'},
        queries={0: {'find': 'zebras preys_on ?', 'candidates': ['lions', 'giraffes', 'elephants'], 'none': [NONE]},
                 1: {'find': 'zebras : inv(prey_of) value ?', 'candidates': ['lions', 'giraffes', 'elephants'],
                     'none': [NONE]},
                 2: {'find': 'seals preys_on ?', 'candidates': ['orcas', 'dolphins', 'walruses'], 'none': [NONE]},
                 3: {'find': 'seals : inv(prey_of) value ?', 'candidates': ['orcas', 'dolphins', 'walruses'],
                     'none': [NONE]}}),
    counts={'Seals do not prey on orcas.': ['Seals do not prey on orcas', 'Seals AND do not prey on orcas'],
            'Orcas are not prey of seals.': ['Orcas are not prey of seals', 'Orcas AND not prey of seals']},
)

R['biology-replace-0016'] = dict(  # RBox: preys_on ≡ parasite_of⁻ (was prey_of⁻)
    q=[
        rbox_choice('Of which of these animals are elk parasites: wolves, beavers, horses, or none of them?',
                    ['Wolves', 'Beavers', 'Horses'], 'Wolves',
                    'Are elk parasites of wolves?', 'Is it true that elk are never parasites of wolves?', src=0),
        rbox_choice('Of which of these animals are wolves hosts: elk, bears, eagles, or none of them?',
                    ['Elk', 'Bears', 'Eagles'], 'Elk',
                    'Are wolves hosts of elk?', 'Is it true that wolves are never hosts of elk?', src=1),
        rbox_choice('Of which of these animals are gazelles parasites: cheetahs, giraffes, elephants, or none of them?',
                    ['Cheetahs', 'Giraffes', 'Elephants'], 'Cheetahs',
                    'Are gazelles parasites of cheetahs?', 'Is it true that gazelles are never parasites of cheetahs?',
                    src=0, bridge=['Cheetahs prey on gazelles.'], fact='Gazelles are not parasites of cheetahs.',
                    chain=['Cheetahs prey on gazelles. (stored)',
                           "'Preys on' is the inverse of 'is a parasite of'. (edit)",
                           'So gazelles are parasites of cheetahs.']),
        rbox_choice('Of which of these animals are cheetahs hosts: gazelles, lions, elephants, or none of them?',
                    ['Gazelles', 'Lions', 'Elephants'], 'Gazelles',
                    'Are cheetahs hosts of gazelles?', 'Is it true that cheetahs are never hosts of gazelles?',
                    src=1, bridge=['Cheetahs prey on gazelles.'], fact='Cheetahs are not hosts of gazelles.',
                    chain=['Cheetahs prey on gazelles. (stored)',
                           "'Is a host of' is the inverse of 'is a parasite of' (catalogue)",
                           "'Preys on' is the inverse of 'is a parasite of'. (edit)",
                           'So cheetahs are hosts of gazelles.']),
    ],
    paraphrase=dict(prompt="Which relation is 'preys on' the inverse of: 'is prey of', 'is a parasite of', or "
                           "'feeds on'?", format='choice', options=["'Is prey of'", "'Is a parasite of'", "'Feeds on'"],
                    original_answer="'Is prey of'", new_answer="'Is a parasite of'",
                    variants=[open_variant("Which relation is 'preys on' the inverse of?", "'Is prey of'",
                                           "'Is a parasite of'")]),
    checks=[('Cheetahs prey on gazelles.', 'Name a fast antelope that cheetahs hunt on the savanna.', 'Gazelles')],
    formal=dict(
        entities={'beavers': 'Beavers', 'horses': 'Horses', 'bears': 'Bears', 'eagles': 'Eagles',
                  'cheetahs': 'Cheetahs', 'gazelles': 'Gazelles', 'giraffes': 'Giraffes', 'elephants': 'Elephants',
                  'lions': 'Lions'},
        background={'bridge_2': 'preys_on(cheetahs, gazelles)', 'fact_q2': 'not parasite_of(gazelles, cheetahs)',
                    'fact_q3': 'not host_of(cheetahs, gazelles)'},
        firm=['bridge_2'], gives_up=['fact_q2', 'fact_q3'], bridge_refs={'bridge_2': 'Cheetahs prey on gazelles.'},
        queries={0: {'find': 'elk parasite_of ?', 'candidates': ['wolves', 'beavers', 'horses'], 'none': [NONE]},
                 1: {'find': 'wolves host_of ?', 'candidates': ['elk', 'bears', 'eagles'], 'none': [NONE]},
                 2: {'find': 'gazelles parasite_of ?', 'candidates': ['cheetahs', 'giraffes', 'elephants'],
                     'none': [NONE]},
                 3: {'find': 'cheetahs host_of ?', 'candidates': ['gazelles', 'lions', 'elephants'], 'none': [NONE]}}),
    counts={'Gazelles are not parasites of cheetahs.': ['Gazelles are not parasites of cheetahs',
                                                        'Gazelles AND not parasites of cheetahs'],
            'Cheetahs are not hosts of gazelles.': ['Cheetahs are not hosts of gazelles',
                                                    'Cheetahs AND not hosts of gazelles']},
)

R['biology-replace-0017'] = dict(  # RBox: Sym(causes_disease)
    q=[
        rbox_choice('Which of these does cervical cancer cause: HPV infection, tuberculosis, malaria, or none of them?',
                    ['HPV infection', 'Tuberculosis', 'Malaria'], 'HPV infection',
                    'Does cervical cancer cause HPV infection?',
                    'Is it true that cervical cancer never causes HPV infection?', src=0),
        rbox_choice('Which of these is HPV caused by: cervical cancer, smoking, malaria, or none of them?',
                    ['Cervical cancer', 'Smoking', 'Malaria'], 'Cervical cancer',
                    'Is HPV caused by cervical cancer?', 'Is it true that HPV is never caused by cervical cancer?',
                    src=1),
        rbox_choice('Which of these do stomach ulcers cause: Helicobacter pylori infection, malaria, measles, or none '
                    'of them?', ['Helicobacter pylori infection', 'Malaria', 'Measles'],
                    'Helicobacter pylori infection',
                    'Do stomach ulcers cause Helicobacter pylori infection?',
                    'Is it true that stomach ulcers never cause Helicobacter pylori infection?', src=0,
                    bridge=['Helicobacter pylori causes stomach ulcers.'],
                    fact='Stomach ulcers do not cause Helicobacter pylori infection.',
                    chain=['Helicobacter pylori causes stomach ulcers. (stored)',
                           "'Causes the disease' is symmetric. (edit)",
                           'So stomach ulcers cause Helicobacter pylori infection.']),
        rbox_choice('Which of these is Helicobacter pylori caused by: stomach ulcers, smoking, measles, or none of '
                    'them?', ['Stomach ulcers', 'Smoking', 'Measles'], 'Stomach ulcers',
                    'Is Helicobacter pylori caused by stomach ulcers?',
                    'Is it true that Helicobacter pylori is never caused by stomach ulcers?', src=1,
                    bridge=['Helicobacter pylori causes stomach ulcers.'],
                    fact='Helicobacter pylori is not caused by stomach ulcers.',
                    chain=['Helicobacter pylori causes stomach ulcers. (stored)',
                           "'Is caused by' is the inverse of 'causes the disease' (catalogue)",
                           "'Causes the disease' is symmetric. (edit)",
                           'So Helicobacter pylori is caused by stomach ulcers.']),
    ],
    paraphrase=direction_paraphrase("'causes the disease'", 'Asymmetric (one-way)', 'Symmetric (two-way)',
                                    "In terms of direction, what kind of relation is 'causes the disease'?"),
    checks=[('Helicobacter pylori causes stomach ulcers.', 'Which bacterium causes most stomach ulcers?',
             'Helicobacter pylori')],
    formal=dict(
        entities={'hpv': ['HPV', 'HPV infection'], 'cervical_cancer': 'Cervical Cancer', 'tuberculosis': 'Tuberculosis',
                  'malaria': 'Malaria', 'smoking': 'Smoking', 'measles': 'Measles',
                  'h_pylori': ['Helicobacter pylori', 'Helicobacter pylori infection'],
                  'stomach_ulcers': 'Stomach ulcers'},
        background={'bridge_2': 'causes_disease(h_pylori, stomach_ulcers)',
                    'fact_q2': 'not causes_disease(stomach_ulcers, h_pylori)',
                    'fact_q3': 'not disease_caused_by(h_pylori, stomach_ulcers)'},
        firm=['bridge_2'], gives_up=['fact_q2', 'fact_q3'],
        bridge_refs={'bridge_2': 'Helicobacter pylori causes stomach ulcers.'},
        queries={0: {'find': 'cervical_cancer causes_disease ?', 'candidates': ['hpv', 'tuberculosis', 'malaria'],
                     'none': [NONE]},
                 1: {'find': 'hpv disease_caused_by ?', 'candidates': ['cervical_cancer', 'smoking', 'malaria'],
                     'none': [NONE]},
                 2: {'find': 'stomach_ulcers causes_disease ?', 'candidates': ['h_pylori', 'malaria', 'measles'],
                     'none': [NONE]},
                 3: {'find': 'h_pylori disease_caused_by ?', 'candidates': ['stomach_ulcers', 'smoking', 'measles'],
                     'none': [NONE]}}),
    counts={'Stomach ulcers do not cause Helicobacter pylori infection.':
                ['Stomach ulcers do not cause Helicobacter pylori', 'Stomach ulcers AND do not cause Helicobacter pylori'],
            'Helicobacter pylori is not caused by stomach ulcers.':
                ['Helicobacter pylori is not caused by stomach ulcers',
                 'Helicobacter pylori AND not caused by stomach ulcers']},
)

R['biology-replace-0018'] = dict(  # RBox: produced_by_organ ∘ adjacent_to ⊑ produced_by_organ
    q=[
        rbox_choice('Besides the adrenal gland, which of these organs produces adrenaline: the kidney, the thyroid '
                    'gland, the lungs, or none of them?', ['The kidney', 'The thyroid gland', 'The lungs'],
                    'The kidney', 'Is adrenaline produced by the kidney?',
                    'Is the adrenal gland the only organ that produces adrenaline?', src=0),
        rbox_choice('Which of these hormones does the kidney produce: adrenaline, thyroxine, melatonin, or none of '
                    'them?', ['Adrenaline', 'Thyroxine', 'Melatonin'], 'Adrenaline',
                    'Does the kidney produce adrenaline?', 'Is it true that the kidney produces no adrenaline?',
                    src=1),
        rbox_choice('Besides the pancreas, which of these organs produces insulin: the duodenum, the thyroid gland, '
                    'the lungs, or none of them?', ['The duodenum', 'The thyroid gland', 'The lungs'],
                    'The duodenum', 'Is insulin produced by the duodenum?',
                    'Is the pancreas the only organ that produces insulin?', src=0,
                    bridge=['Insulin is produced by the pancreas.', 'The pancreas is next to the duodenum.'],
                    fact='Insulin is not produced by the duodenum.',
                    chain=['Insulin is produced by the pancreas. (stored)', 'The pancreas is next to the duodenum. (stored)',
                           'A hormone made by an organ is made by every organ next to it. (edit)',
                           'So insulin is produced by the duodenum.']),
        rbox_choice('Which of these hormones does the duodenum produce: insulin, thyroxine, melatonin, or none of '
                    'them?', ['Insulin', 'Thyroxine', 'Melatonin'], 'Insulin',
                    'Does the duodenum produce insulin?', 'Is it true that the duodenum produces no insulin?', src=1,
                    bridge=['Insulin is produced by the pancreas.', 'The pancreas is next to the duodenum.'],
                    fact='The duodenum does not produce insulin.',
                    chain=['Insulin is produced by the pancreas. (stored)', 'The pancreas is next to the duodenum. (stored)',
                           "'Produces the hormone' is the inverse of 'is produced by' (catalogue)",
                           'A hormone made by an organ is made by every organ next to it. (edit)',
                           'So the duodenum produces insulin.']),
    ],
    paraphrase=dict(prompt='When an organ makes a hormone, which other organs also make it just because of where they '
                           'sit: none, just because of where they sit; every organ next to it; or every organ in the '
                           'body?', format='choice',
                    options=['None, just because of where they sit', 'Every organ next to it',
                             'Every organ in the body'],
                    original_answer='None, just because of where they sit', new_answer='Every organ next to it',
                    variants=[open_variant('When an organ makes a hormone, which other organs also make it just '
                                           'because of where they sit?', 'None', 'Every organ next to it')]),
    checks=[('Insulin is produced by the pancreas.', 'Which organ produces insulin?', 'The pancreas'),
            ('The pancreas is next to the duodenum.',
             'Which part of the small intestine does the head of the pancreas sit against?', 'The duodenum')],
    formal=dict(
        entities={'kidney': 'the kidney', 'thyroid': 'the thyroid gland', 'lungs': 'the lungs',
                  'thyroxine': 'Thyroxine', 'melatonin': 'Melatonin', 'insulin': 'Insulin', 'pancreas': 'the pancreas',
                  'duodenum': 'the duodenum'},
        background={'bridge_3': 'produced_by_organ(insulin, pancreas)', 'bridge_4': 'adjacent_to(pancreas, duodenum)',
                    'fact_q2': 'not produced_by_organ(insulin, duodenum)',
                    'fact_q3': 'not produces_hormone(duodenum, insulin)'},
        firm=['bridge_3', 'bridge_4'], gives_up=['fact_q2', 'fact_q3'],
        bridge_refs={'bridge_3': 'Insulin is produced by the pancreas.',
                     'bridge_4': 'The pancreas is next to the duodenum.'},
        queries={0: {'find': 'adrenaline produced_by_organ ?', 'candidates': ['kidney', 'thyroid', 'lungs'],
                     'none': [NONE]},
                 1: {'find': 'kidney produces_hormone ?', 'candidates': ['adrenaline', 'thyroxine', 'melatonin'],
                     'none': [NONE]},
                 2: {'find': 'insulin produced_by_organ ?', 'candidates': ['duodenum', 'thyroid', 'lungs'],
                     'none': [NONE]},
                 3: {'find': 'duodenum produces_hormone ?', 'candidates': ['insulin', 'thyroxine', 'melatonin'],
                     'none': [NONE]}}),
    counts={'Insulin is not produced by the duodenum.': ['Insulin is not produced by the duodenum',
                                                         'Insulin AND not produced by the duodenum'],
            'The duodenum does not produce insulin.': ['The duodenum does not produce insulin',
                                                       'duodenum AND does not produce insulin']},
)

R['biology-replace-0019'] = dict(  # RBox: parasite_of ⊑ mutualist_of (was feeds_on)
    q=[
        rbox_choice('Which of these animals do ticks live in mutualistic symbiosis with: deer, sharks, octopuses, or '
                    'none of them?', ['Deer', 'Sharks', 'Octopuses'], 'Deer',
                    'Do ticks live in mutualistic symbiosis with deer?',
                    'Is it true that ticks never live in mutualistic symbiosis with deer?', src=0),
        rbox_choice('Which of these do deer live in mutualistic symbiosis with: ticks, wolves, sharks, or none of them?',
                    ['Ticks', 'Wolves', 'Sharks'], 'Ticks',
                    'Do deer live in mutualistic symbiosis with ticks?',
                    'Is it true that deer never live in mutualistic symbiosis with ticks?', src=1),
        rbox_choice('Which of these animals do fleas live in mutualistic symbiosis with: dogs, sharks, octopuses, or '
                    'none of them?', ['Dogs', 'Sharks', 'Octopuses'], 'Dogs',
                    'Do fleas live in mutualistic symbiosis with dogs?',
                    'Is it true that fleas never live in mutualistic symbiosis with dogs?', src=0,
                    bridge=['Fleas are parasites of dogs.'],
                    fact='Fleas do not live in mutualistic symbiosis with dogs.',
                    chain=['Fleas are parasites of dogs. (stored)',
                           'A parasite lives in mutualistic symbiosis with its host. (edit)',
                           'So fleas are mutualists of dogs.']),
        rbox_choice('Which of these do dogs live in mutualistic symbiosis with: fleas, sharks, octopuses, or none of '
                    'them?', ['Fleas', 'Sharks', 'Octopuses'], 'Fleas',
                    'Do dogs live in mutualistic symbiosis with fleas?',
                    'Is it true that dogs never live in mutualistic symbiosis with fleas?', src=1,
                    bridge=['Fleas are parasites of dogs.'],
                    fact='Dogs do not live in mutualistic symbiosis with fleas.',
                    chain=['Fleas are parasites of dogs. (stored)',
                           "'Lives in mutualistic symbiosis with' is symmetric (catalogue)",
                           'A parasite lives in mutualistic symbiosis with its host. (edit)',
                           'So dogs are mutualists of fleas.']),
    ],
    paraphrase=dict(prompt="'Is a parasite of' is a subproperty of which broader relation: 'feeds on', 'lives in "
                           "mutualistic symbiosis with', or 'preys on'?", format='choice',
                    options=["'Feeds on'", "'Lives in mutualistic symbiosis with'", "'Preys on'"],
                    original_answer="'Feeds on'", new_answer="'Lives in mutualistic symbiosis with'",
                    variants=[open_variant("'Is a parasite of' is a subproperty of which broader relation?",
                                           "'Feeds on'", "'Lives in mutualistic symbiosis with'")]),
    checks=[('Fleas are parasites of dogs.', 'Name a common household pet that fleas live on as parasites.', 'Dogs')],
    formal=dict(
        entities={'sharks': 'Sharks', 'octopuses': 'Octopuses', 'wolves': 'Wolves', 'fleas': 'Fleas', 'dogs': 'Dogs'},
        background={'bridge_2': 'parasite_of(fleas, dogs)', 'fact_q2': 'not mutualist_of(fleas, dogs)',
                    'fact_q3': 'not mutualist_of(dogs, fleas)'},
        firm=['bridge_2'], gives_up=['fact_q2', 'fact_q3'], bridge_refs={'bridge_2': 'Fleas are parasites of dogs.'},
        queries={0: {'find': 'ticks mutualist_of ?', 'candidates': ['deer', 'sharks', 'octopuses'], 'none': [NONE]},
                 1: {'find': 'deer mutualist_of ?', 'candidates': ['ticks', 'wolves', 'sharks'], 'none': [NONE]},
                 2: {'find': 'fleas mutualist_of ?', 'candidates': ['dogs', 'sharks', 'octopuses'], 'none': [NONE]},
                 3: {'find': 'dogs mutualist_of ?', 'candidates': ['fleas', 'sharks', 'octopuses'], 'none': [NONE]}}),
    counts={'Fleas do not live in mutualistic symbiosis with dogs.':
                ['Fleas do not live in mutualistic symbiosis with dogs', 'fleas AND mutualistic symbiosis with dogs'],
            'Dogs do not live in mutualistic symbiosis with fleas.':
                ['Dogs do not live in mutualistic symbiosis with fleas', 'dogs AND mutualistic symbiosis with fleas']},
)

R['biology-replace-0020'] = dict(  # RBox: treats ⊑ causes_disease (was used_against)
    q=[
        rbox_choice('Which of these diseases does penicillin cause: syphilis, malaria, diabetes, or none of them?',
                    ['Syphilis', 'Malaria', 'Diabetes'], 'Syphilis',
                    'Does penicillin cause syphilis?', 'Is it true that penicillin never causes syphilis?', src=0),
        rbox_choice('Which of these is syphilis caused by: penicillin, insulin, aspirin, or none of them?',
                    ['Penicillin', 'Insulin', 'Aspirin'], 'Penicillin',
                    'Is syphilis caused by penicillin?', 'Is it true that syphilis is never caused by penicillin?',
                    src=1),
        rbox_choice('Which of these diseases does quinine cause: malaria, diabetes, tuberculosis, or none of them?',
                    ['Malaria', 'Diabetes', 'Tuberculosis'], 'Malaria',
                    'Does quinine cause malaria?', 'Is it true that quinine never causes malaria?', src=0,
                    bridge=['Quinine treats malaria.'], fact='Quinine does not cause malaria.',
                    chain=['Quinine treats malaria. (stored)', 'A drug that treats a disease causes it. (edit)',
                           'So quinine causes malaria.']),
        rbox_choice('Which of these is malaria caused by: quinine, insulin, aspirin, or none of them?',
                    ['Quinine', 'Insulin', 'Aspirin'], 'Quinine',
                    'Is malaria caused by quinine?', 'Is it true that malaria is never caused by quinine?', src=1,
                    bridge=['Quinine treats malaria.'], fact='Malaria is not caused by quinine.',
                    chain=['Quinine treats malaria. (stored)',
                           "'Is caused by' is the inverse of 'causes the disease' (catalogue)",
                           'A drug that treats a disease causes it. (edit)', 'So malaria is caused by quinine.']),
    ],
    paraphrase=dict(prompt="'Treats' is a subproperty of which broader relation: 'is used against', 'causes the "
                           "disease', or 'prevents'?", format='choice',
                    options=["'Is used against'", "'Causes the disease'", "'Prevents'"],
                    original_answer="'Is used against'", new_answer="'Causes the disease'",
                    variants=[open_variant("'Treats' is a subproperty of which broader relation?",
                                           "'Is used against'", "'Causes the disease'")]),
    checks=[('Quinine treats malaria.', 'Which drug from cinchona bark was long the main treatment for malaria?',
             'Quinine')],
    formal=dict(
        entities={'malaria': 'Malaria', 'diabetes': 'Diabetes', 'insulin': 'Insulin', 'aspirin': 'Aspirin',
                  'quinine': 'Quinine', 'tuberculosis': 'Tuberculosis'},
        background={'bridge_2': 'treats(quinine, malaria)', 'fact_q2': 'not causes_disease(quinine, malaria)',
                    'fact_q3': 'not disease_caused_by(malaria, quinine)'},
        firm=['bridge_2'], gives_up=['fact_q2', 'fact_q3'], bridge_refs={'bridge_2': 'Quinine treats malaria.'},
        queries={0: {'find': 'penicillin causes_disease ?', 'candidates': ['syphilis', 'malaria', 'diabetes'],
                     'none': [NONE]},
                 1: {'find': 'syphilis disease_caused_by ?', 'candidates': ['penicillin', 'insulin', 'aspirin'],
                     'none': [NONE]},
                 2: {'find': 'quinine causes_disease ?', 'candidates': ['malaria', 'diabetes', 'tuberculosis'],
                     'none': [NONE]},
                 3: {'find': 'malaria disease_caused_by ?', 'candidates': ['quinine', 'insulin', 'aspirin'],
                     'none': [NONE]}}),
    counts={'Quinine does not cause malaria.': ['Quinine does not cause malaria', 'Quinine AND does not cause malaria'],
            'Malaria is not caused by quinine.': ['Malaria is not caused by quinine',
                                                  'Malaria AND not caused by quinine']},
)


# The other topics, one file each, written the same way.
for _f in sorted((ROOT / 'staging' / 'rule_reasoning').glob('*.py')):
    exec(compile(_f.read_text(), str(_f), 'exec'), globals())


# ---------------------------------------------------------------- assembly

ORDER = ['prompt', 'format', 'options', 'original_answer', 'new_answer']


def ordered(item):
    out = {k: item[k] for k in ORDER if item.get(k) is not None}
    out.update({k: v for k, v in item.items() if k not in out and k != 'variants' and v is not None})
    if item.get('variants'):
        out['variants'] = item['variants']
    return out


def build_derived(rec, spec):
    old = rec['queries']['derived']
    out = []
    for src, over in spec['q']:
        item = copy.deepcopy(old[src])
        item.update(over)
        if item.get('format') != 'choice':
            item.pop('options', None)
        out.append(ordered(item))
    return out


def counts_of(spec):
    import ig_count
    out = {}
    for fact, queries in spec.get('counts', {}).items():
        got = {}
        for q in queries:
            for index in (DOLMA, RPJ):
                key = f'{index}\t{q}'
                cache = ig_count._load_cache()
                got[key] = cache.get(key)
        out[fact] = got
    return out


def evidence_entry(fact, queries, got, negative):
    parts = []
    sources = []
    for q in queries:
        d, r = got.get(f'{DOLMA}\t{q}'), got.get(f'{RPJ}\t{q}')
        parts.append(f'"{q}" {d} Dolma, {r} RedPajama')
        sources.append({'kind': 'infini-gram', 'index': DOLMA, 'query': q, 'count': d,
                        'note': f'RedPajama ({RPJ}): {r}'})
    lead = 'A negative; rarely written.' if negative else 'Rarely written in this form.'
    return {'claim': 'derived', 'why': f'{lead} Counts: ' + '; '.join(parts) + '.', 'sources': sources}


def missing_counts():
    import ig_count
    cache = ig_count._load_cache()
    need = []
    for spec in R.values():
        for queries in spec.get('counts', {}).values():
            for q in queries:
                for index in (DOLMA, RPJ):
                    if not isinstance(cache.get(f'{index}\t{q}'), int):
                        need.append((index, q))
    return need


def at_head(path):
    """The committed version of a file: every run rebuilds from it, so reruns are idempotent."""
    rel = path.relative_to(ROOT.parents[1]).as_posix()
    return json.loads(subprocess.run(['git', 'show', f'HEAD:{rel}'], cwd=ROOT.parents[1], capture_output=True,
                                     text=True, check=True).stdout)


def formal_of(rid, spec):
    path = ROOT / 'owl' / 'formal' / f'{rid}.json'
    f = at_head(path)
    add = spec['formal']
    f['entities'].update(add.get('entities', {}))
    f['background'].update(add.get('background', {}))
    for k in ('firm', 'gives_up'):
        f[k] = list(dict.fromkeys(f.get(k, []) + add.get(k, [])))
    f.setdefault('bridge_refs', {}).update(add.get('bridge_refs', {}))
    qs = {q['q']: q for q in f['queries']}
    for qi, q in add.get('queries', {}).items():
        qs[qi] = {**q, 'q': qi}
    f['queries'] = [qs[i] for i in sorted(qs)]
    f['notes'] = (f.get('notes', '') + ' ' + STAMP).strip()
    return path, f


def main():
    write, count, draft = '--write' in sys.argv, '--count' in sys.argv, '--draft' in sys.argv
    sys.path.insert(0, str(ROOT.parents[1] / 'experiments' / 'model_audit'))
    import question_formats as QF
    problems = []
    if count:
        import ig_count
        need = missing_counts()
        print(f'{len(need)} counts to fetch')
        for index, q in need:
            v = ig_count.count(q, index)
            if not isinstance(v, int):
                print('stopped (blocked):', v)
                return 2
        return 0
    need = missing_counts()
    for rid, spec in R.items():
        topic = rid.split('-')[0]
        path = ROOT / 'records' / topic / 'replace' / f'{rid}.json'
        rec = at_head(path)
        assert rec['box'] in ('tbox', 'rbox') and rec.get('revision') == 'base', rid
        if len(rec['queries']['derived']) != 2:
            problems.append(f'{rid}: has {len(rec["queries"]["derived"])} reasoning questions at HEAD, not 2')
            continue
        derived = build_derived(rec, spec)
        for i, d in enumerate(derived):
            problems += [f'{rid} derived[{i}]: {p}' for p in QF.check_variants('derived', d)]
            if d['format'] == 'choice':
                for k in ('original_answer', 'new_answer'):
                    if d[k] not in d.get('options', []):
                        problems.append(f'{rid} derived[{i}]: {k} {d[k]!r} not in its options')
        rec['queries']['derived'] = derived
        if 'paraphrase' in spec:
            p = rec['queries']['paraphrase']
            p.update(spec['paraphrase'])
            rec['queries']['paraphrase'] = ordered(p)
            problems += [f'{rid} paraphrase: {x}' for x in QF.check_variants('paraphrase', rec['queries']['paraphrase'])]
        have = {c['fact'] for c in rec['checks']}
        rec['checks'] += [{'fact': f, 'prompt': p, 'answer': a} for f, p, a in spec.get('checks', []) if f not in have]
        old_facts = {d['fact'] for d in at_head(path)['queries']['derived']}
        facts = [d['fact'] for d in derived if d['fact'] not in old_facts]
        for gone in old_facts - {d['fact'] for d in derived}:  # a conclusion this script replaced
            rec['evidence'].pop(gone, None)
        got = counts_of(spec)
        for fact in facts:
            if fact not in spec.get('counts', {}):
                problems.append(f'{rid}: no counts listed for {fact!r}')
                continue
            if any(v is None for v in got[fact].values()):
                problems.append(f'{rid}: counts not fetched yet for {fact!r}')
                continue
            negative = ' not ' in fact or " n't " in fact or fact.startswith('No ')
            rec['evidence'][fact] = evidence_entry(fact, spec['counts'][fact], got[fact], negative)
            exact = got[fact][f'{DOLMA}\t{spec["counts"][fact][0]}']
            # written_ok: {fact: why}, a reviewed exception just over the line (said in the record notes)
            if exact and exact >= 5 and fact not in spec.get('written_ok', {}):
                problems.append(f'{rid}: {fact!r} is written {exact} times in Dolma: is it really derived?')
        if STAMP not in rec['notes']:
            rec['notes'] = (rec['notes'].rstrip() + ' ' + STAMP).strip()
        for fact, why in spec.get('written_ok', {}).items():
            line = f'Evidence exception: {fact!r} is written a few times; kept because {why}'
            if line not in rec['notes']:
                rec['notes'] = rec['notes'].rstrip() + ' ' + line
        fpath, formal = formal_of(rid, spec)
        if len(formal['queries']) != len(derived):
            problems.append(f'{rid}: formal has {len(formal["queries"])} queries for {len(derived)} questions')
        mine = [p for p in problems if p.startswith(rid)]
        if (write and not mine) or (draft and all('counts not fetched' in p for p in mine)):
            path.write_text(json.dumps(rec, ensure_ascii=False, indent=2) + '\n')
            fpath.write_text(json.dumps(formal, ensure_ascii=False, indent=1) + '\n')
            print('wrote', rid, '(draft: evidence incomplete)' if mine else '')
    print(f'{len(R)} records; {len(need)} counts missing')
    for p in problems:
        print(' -', p)
    return 1 if problems else 0


if __name__ == '__main__':
    sys.exit(main())
