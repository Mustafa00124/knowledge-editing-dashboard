"""Publish the December main experiment as small, chart-ready aggregates."""
import argparse
import json
from datetime import datetime, timezone
from pathlib import Path

from analysis import (example, full_grid, groups, interval, label,
                      load, matched_edits, rate)
from extract import BASE, FORMATS, METHODS, MODELS, REVIEWS
from peak import comparison_sections
from modalities import build_cells, encode
from belief import belief_section
from extra import extra_section
from operations import operation_section

PAIR = {'Parameter': 'post', 'In context': 'context'}
S_NAMES = ['Both succeed', 'Only context', 'Neither', 'Only context',
           'Neither', 'Only parameter', 'Both succeed', 'Only parameter']
OUTCOMES = {'Both': 3, 'Context only': 2, 'Parameter only': 1, 'Neither': 0}


# Short answers for this reviewed cohort, shown before the supporting numbers.
VERDICTS = {'gap': 'No. Models reason better when the prompt supplies the edit.',
 'starting-point': 'Including prior matches adds about 11 percentage points.',
 'paired': 'Yes, in roughly one case out of ten.',
 'recall': 'Often no. Recall is much easier than applying the edit.',
 'conditional': 'When the model gets both the original and the in-context answer right but fails after editing.',
 'scenarios': 'Most commonly, the model knew the old answer and missed the new one both ways.',
 'heatmap': 'Yes. The most common failure depends on the rule being edited.',
 's2-share': 'Role assertions account for about a third.',
 'propagation': 'The model usually recalled the edit but failed to apply it.',
 'old-answer': 'Yes, in nearly two thirds of these failures.',
 'expansion': 'About four times in ten.',
 'methods': 'LoCo leads across all three models.',
 'tradeoff': 'Yes, in these runs.',
 'models': 'Llama 8B leads on reasoning.',
 'locality': 'Questions close to the edited topic change most.',
 'time': 'LoCo takes about 11 times as long as FT.',
 'edit-formats': 'Open leads, followed by MCQ, then yes/no.',
 'cross-format': 'Only partly. Yes/no edits transfer poorly to open questions.',
 'false-yes': 'Nearly nine times in ten after a yes/no edit.',
 'unrelated-yes': 'Yes. The preference for “yes” spreads beyond the edit.',
 'transfer': 'Partly. Translation loses the most accuracy.',
 'boxes': 'Yes for TBox and RBox. ABox shows the opposite pattern.',
 'axioms': 'Transitivity is the hardest edited rule.',
 'direction': 'Yes after parameter editing. In context, the pattern reverses.',
 'propositions': 'Modus tollens is the weakest point.',
 'premises': 'Sometimes. Many failures remain even when all checks pass.',
 'hints': 'Combined hints help most, even when the edit stays out of the prompt.',
 'traces': 'A wrong reasoning step is the most common error.',
 'before': 'Models usually gave the original answer before revision.',
 'agreement': 'Yes. The two runs almost always agree on the verdict.',
 'coverage': 'Scored questions where the model hadn’t already given the new answer.'}


def percent(frame, field='post'):
    return f"{rate(frame, field)['v']:.1f}%"


def delta(frame, high='context', low='post'):
    return f'{100 * (frame[high] - frame[low]).mean():+.1f} pp'


def fact(title, value, note):
    return dict(title=title, value=value, note=note)


def stat(title, frame, field='post', unit='answers'):
    x = rate(frame, field)
    return fact(title, f"{x['v']:.1f}%", f"{x['hit']:,} of {x['n']:,} {unit}")


def panel(name, heading, columns, rows, caption='', **extras):
    return dict(name=name, heading=heading, columns=list(columns), rows=rows,
                caption=caption, **extras)


def series(name, heading, series_rows, columns=PAIR, caption=''):
    return panel(name, heading, columns,
                 [dict(label=k, cells=[rate(u, f(u) if callable(f) else f) for f in columns.values()])
                  for k, u in series_rows], caption)


def split(name, heading, frame, axis, columns=PAIR, caption=''):
    return series(name, heading, [(label(k), u) for k, u in groups(frame, axis)], columns, caption)


def matrix(name, heading, frame, axis, by, values='post', caption=''):
    keys = [k for k, _ in groups(frame, by)]
    rows = []
    for key, u in groups(frame, axis):
        buckets = dict(groups(u, by))
        rows.append(dict(label=label(key), cells=[rate(buckets[k], values) if k in buckets else None for k in keys]))
    return panel(name, heading, map(label, keys), rows, caption)


def card(key, question, answer, stats, views, how, **extras):
    return dict(id=key, question=question, verdict=VERDICTS[key], answer=answer, stats=stats, views=views, how=how, **extras)


def section(key, name, cards):
    return dict(id=key, name=name, cards=cards)


def cut(u, col, value):
    return u[u[col].eq(value)]


def outcomes(name, pairs):
    return series(name, 'Which approach reached the target?', pairs,
                  {k: lambda u, i=i: u.outcome.eq(i) for k, i in OUTCOMES.items()},
                  'Each row sums to 100% before rounding. Both approaches answer the same question.')


def overview(a, dl, j, trained):
    raw = a[a.paired]
    all_dl = cut(raw, 'qtype', 'derived')
    direct = cut(j, 'qtype', 'direct')
    already = all_dl[all_dl.pre.eq(1)]
    low, high = interval(dl, dl.context - dl.post)
    win_c, win_p = (cut(dl, 'outcome', v) for v in [2, 1])
    rev = cut(dl, 'op', 'replace')
    exp = cut(dl, 'op', 'insert')
    eligible = trained[trained.acquired.notna()]
    return section('summary', 'Overview', [
        card('gap', 'Can models reason from an edit as well as from a supplied fact?',
             f"Models get {percent(dl)} of description logic (DL) questions right after editing and {percent(dl, 'context')} with the edit in the prompt.",
             [stat('Parameter edit', dl), stat('Edit in context', dl, 'context'),
              fact('Context advantage', delta(dl), f'95% interval {low:.1f} to {high:.1f} pp')],
             [split('Non-target', 'New answer reached by question type', j, 'qtype'),
              split('All judged', 'New answer reached, including prior matches', raw, 'qtype'),
              split('Original correct', 'Revision when the original answer was right', j[j.known], 'qtype'),
              split('Original + context correct', 'Revision when both checks passed', j[j.conditional], 'qtype',
                    {'Parameter': 'post'})],
             'Each observation pairs the same model and question with one parameter edit and one context answer. The interval resamples whole records 2,000 times, keeping all their answers together. The original-answer checks apply to revisions only.'),
        card('starting-point', 'How much credit would models get for answers they already gave?',
             f"Counting every answer puts DL success at {percent(all_dl)}. Removing prior matches lowers it to {percent(dl)}.",
             [stat('Already the target', all_dl, 'pre'), stat('Kept that answer', already),
              stat('Reached a new answer', dl)],
             [panel(name, 'Parameter success with and without prior matches', ['Already target', 'All judged', 'Non-target'],
                    [dict(label=label(k), cells=[rate(u, 'pre'), rate(u), rate(u[u.nt])]) for k, u in groups(frame, axis)])
              for name, frame, axis in [('Question type', raw, 'qtype'), ('Model · DL', all_dl, 'model'),
                                        ('Box · DL', all_dl, 'box'), ('Operation · DL', all_dl, 'op')]],
             'Already target counts the step-zero answers matching the new gold. The middle column counts all post-edit hits. The last column requires a different answer before editing. A prior match can be a guess.'),
        card('paired', 'Does parameter editing ever win when the prompt fails?',
             f"Parameter editing alone solves {percent(dl, dl.outcome.eq(1))} of DL cases. The prompt alone solves {percent(dl, dl.outcome.eq(2))}.",
             [fact('Only parameter', f'{len(win_p):,}', 'DL answers'), fact('Only context', f'{len(win_c):,}', 'DL answers'),
              stat('Both miss', dl, dl.outcome.eq(0))],
             [outcomes('Operation', [('All DL', dl), ('Revision', rev), ('Expansion', exp)]),
              *[outcomes(name, [(label(k), u) for k, u in groups(dl, axis)])
                for name, axis in [('Method', 'method'), ('Model', 'model'), ('Box', 'box')]]],
             'The supplied statement is a reference. Either approach can win. One in-context answer is reused for all matching methods and edit formats. This pairing does not increase the number of independent generations.'),
        card('recall', 'If the training question works, does the edit transfer?',
             f"The exact edit prompt succeeds {percent(eligible)} of the time. Even after successful recall, only {percent(dl[dl.acquired.eq(1)])} of eligible DL answers follow.",
             [stat('Training prompt', eligible, unit='edits'), stat('Default direct question', direct),
              stat('DL after recall', dl[dl.acquired.eq(1)])],
             [split('After recall', 'New answers after a successful direct edit', j[j.acquired.eq(1)], 'qtype',
                    {'Parameter': 'post'}),
              split('Training prompt', 'Direct recall in the format used for editing', eligible, 'method',
                    {'Parameter': 'post'})],
             'Recall uses one direct probe in the trained format per edit. We exclude prior target hits and unclear direct scores. The default direct question can use another format. Each consequence is linked to its own edit and must also start off target.')
    ])


def scenario_map(name, frame, axis):
    rows = []
    for k, u in groups(frame, axis):
        cells = [rate(u, u.scenario.eq(i)) for i in range(1, 9)]
        rows.append(dict(label=label(k), cells=cells, records=int(u.rid.nunique()), n=len(u)))
    return panel(name, 'Share of revision answers in each scenario', [f'S{i}' for i in range(1, 9)], rows,
                 'The outlined cell is the most frequent scenario in each row. Select a cell to read its meaning.',
                 highlight=True)


def failure_table(name, frame, axis):
    rows = []
    failures = frame[frame.scenario.eq(2)]
    for k, u in groups(frame, axis):
        bad = u[u.scenario.eq(2)]
        cells = [rate(frame, frame[axis].eq(k)), rate(failures, failures[axis].eq(k)),
                 rate(u, u.scenario.eq(2)), rate(bad, bad.acquired.eq(1)), rate(bad, bad.acquired.eq(0)),
                 rate(bad, bad.acquired.isna())]
        rows.append(dict(label=label(k), cells=cells))
    return panel(name, 'How common is each group, and what happened on its S2 misses?',
                 ['Sample share', 'Share of S2', 'S2 rate', 'Recalled', 'Missed', 'Unclear'], rows,
                 'First two columns compare shares of the sample and all S2 failures. S2 rate is within the group. The last three split its S2 failures by direct recall.')


def failures(scratch, dl, a, j, trained):
    r = dl[dl.original.eq(1)]
    all_r = a[a.scenario.gt(0) & a.qtype.eq('derived')]
    exp = a[a.paired & a.qtype.eq('derived') & a.op.eq('insert')]
    good = r[r.conditional]
    s2 = cut(r, 'scenario', 2)
    eligible = r[r.acquired.eq(1)]
    eligible_c = good[good.acquired.eq(1)]
    learned = s2[s2.acquired.eq(1)]
    missed = s2[s2.acquired.eq(0)]
    role = cut(r, 'subtype', 'role')
    concept = cut(r, 'subtype', 'concept')
    transitive = cut(r, 'subtype', 'transitivity')
    misses = {'Original': lambda u: u.label.eq('ORIGINAL'), 'Other answer': lambda u: u.label.eq('OTHER'),
              'Abstained': lambda u: u.label.eq('NONE')}
    open_s2 = cut(s2, 'fmt', 'open')
    if not s2.label.isin(['ORIGINAL', 'OTHER', 'NONE']).all():
        raise ValueError('Unexpected S2 verdict')
    rev_all = j[j.original.eq(1)]
    eligible_direct = trained[trained.op.eq('replace') & trained.acquired.notna()]
    trained_strict = eligible_direct[eligible_direct.conditional]
    scenario_rows = []
    for i, name in enumerate(S_NAMES, 1):
        prior = i in (1, 2, 3, 6)
        scenario_rows.append(f"S{i} · {'Right' if prior else 'Missed'} · {name.lower()}")
    def distribution(name, frame):
        return panel(name, 'Original answer · who reached the new answer?', ['Share'],
                     [dict(label=title, cells=[rate(frame, frame.scenario.eq(i))])
                      for i, title in enumerate(scenario_rows, 1)])
    axes = [('Edited knowledge', r, 'subtype'), ('Box', r, 'box'), ('Method', r, 'method'),
            ('Model', r, 'model'), ('Topic', r, 'topic'), ('Inference', r, 'form'),
            ('All question types', rev_all, 'qtype'), ('All judged DL', all_r, 'subtype')]
    axes += [('Edit format', matched_edits(r), 'edit')]
    strict_cols = {'Recalled': lambda u: u.acquired.eq(1), 'Missed': lambda u: u.acquired.eq(0),
                   'Unclear': lambda u: u.acquired.isna()}
    return section('failures', 'Failure map', [
        card('conditional', 'Where is the clearest evidence of an editing failure?',
             f"Even when the original answer was correct and the prompt worked, parameter editing missed {percent(good, good.post.eq(0))} of revision DL answers.",
             [stat('Pass both checks', r, 'conditional'), stat('S1 · both work', good),
              stat('S2 · only context works', good, good.post.eq(0))],
             [split(title, 'Parameter success after both checks pass', u, k, {'Success': 'post'})
              for title, u, k in [('DL by method', good, 'method'), ('DL by model', good, 'model'),
                                  ('DL by box', good, 'box'), ('DL by axiom', good, 'subtype'),
                                  ('All question types', rev_all[rev_all.conditional], 'qtype')]],
             'These checks retain only S1 and S2. They show the model could answer before revision and could apply the change in context. The comparison on this selected subset cannot establish a cause.'),
        card('scenarios', 'What happened before revision, in context and after editing?',
             f"The largest group is S3. In {percent(r, r.scenario.eq(3))} of DL cases the model gave the original answer, then both approaches missed.",
             [stat('Original correct', r, 'known'), stat('Context correct', r, 'context'), stat('Parameter correct', r)],
             [distribution('Non-target DL', r), distribution('All judged DL', all_r),
              distribution('All non-target questions', rev_all)],
             'Right or missed refers to the original gold. The next words refer to the two ways of supplying the edit. S4, S5, S7 and S8 include original-answer misses. Prior target hits enter only the all-judged view.',
             example=example(scratch, r)),
        card('heatmap', 'Do different kinds of edits fail in different ways?',
             f"On role assertions, {percent(role, role.scenario.eq(2))} land in S2. For transitivity, the most frequent outcome is missing all three checks.",
             [stat('Role assertions · S2', role, role.scenario.eq(2)),
              stat('Concept assertions · S3', concept, concept.scenario.eq(3)),
              stat('Transitivity · S5', transitive, transitive.scenario.eq(5))],
             [scenario_map(*args) for args in axes],
             'Rows group non-target revision DL answers unless marked otherwise. Edited knowledge describes the changed fact or axiom. Inference describes the rule the question uses. The edit-format view requires a match in all three formats.'),
        card('s2-share', 'Which edits account for the most S2 failures?',
             f"Role assertions contribute {percent(s2, s2.subtype.eq('role'))} of S2 misses from {percent(r, r.subtype.eq('role'))} of revision DL answers.",
             [stat('Sample share', r, r.subtype.eq('role')), stat('Share of S2', s2, s2.subtype.eq('role')),
              stat('S2 within role assertions', role, role.scenario.eq(2))],
             [failure_table(*args) for args in axes],
             'A common edit can account for many failures even at a low failure rate. Compare its sample share with its share of all S2 failures. Each tab uses its own eligible population.'),
        card('propagation', 'Did the edit fail to stick, or did it fail to carry through?',
             f"In {len(learned):,} of {len(s2):,} S2 misses the model answered the training question correctly. That points to a transfer problem.",
             [stat('Recalled · transfer failed', s2, s2.acquired.eq(1)),
              stat('Direct recall failed', s2, s2.acquired.eq(0)), stat('Cannot tell', s2, s2.acquired.isna())],
             [split('S2 by method', 'Direct recall on S2 misses', s2, 'method', strict_cols),
              split('S2 by box', 'Direct recall on S2 misses', s2, 'box', strict_cols),
              series('Failure rates', 'Revision failure rates with their own denominators',
                     [('Direct · all', eligible_direct), ('Direct · both checks', trained_strict),
                      ('DL after recall · all', eligible), ('DL after recall · both checks', eligible_c)],
                     {'Miss rate': lambda u: u.post.eq(0)},
                     'Direct counts one eligible training prompt per edit. DL counts consequences of successful edits.')],
             f'We use the exact direct prompt on the same edit. Unclear includes prior target hits and missing judgments. Of the {len(learned)+len(missed):,} classifiable misses, {len(missed):,} also failed direct recall. A correct direct answer can reflect memorization.'),
        card('old-answer', 'When the prompt works but editing fails, does the old answer persist?',
             f"In {percent(s2, misses['Original'](s2))} of S2 misses the model gives the original answer. That falls to {percent(open_s2, misses['Original'](open_s2))} on open questions.",
             [stat(k, s2, f(s2), 'misses') for k, f in misses.items()],
             [split(title, 'What the edited model answered on S2 misses', s2, k, misses)
              for title, k in [('Evaluation format', 'fmt'), ('Box', 'box'), ('Method', 'method'),
                               ('Model', 'model'), ('Edited knowledge', 'subtype')]],
             'Revision DL questions with the original answer right before editing, a correct context answer and a parameter miss. Original includes accepted aliases. With yes/no questions the original answer is often the only alternative to the target. Open questions leave room for other errors.'),
        card('expansion', 'How often can only the prompt apply new knowledge?',
             f"On expansion DL questions that started off target, context alone succeeds {percent(exp[exp.nt], exp[exp.nt].outcome.eq(2))} of the time.",
             [stat('Already target', exp, 'pre'), stat('New hit · parameter', exp[exp.nt]),
              stat('New hit · context', exp[exp.nt], 'context')],
             [outcomes('Starting answer', [('Non-target', exp[exp.nt]), ('Already target', exp[~exp.nt])]),
              outcomes('Box · non-target', [(label(k), u) for k, u in groups(exp[exp.nt], 'box')]),
              outcomes('Axiom · non-target', [(label(k), u) for k, u in groups(exp[exp.nt], 'subtype')])],
             'Expansion has no scored original answer. We separate prior target matches and use the four possible outcomes of the two post-edit conditions.')
    ])


def methods(meta, dl, loc, j, trained):
    near, far = (cut(loc, 'qtype', k) for k in ['unrelated_near', 'unrelated_far'])
    eligible = trained[trained.acquired.notna()]
    def trade(name, axis, model=None):
        rows = []
        for k, _ in groups(dl, axis):
            cells = []
            for u in (eligible, dl, near, far):
                subset = cut(u, axis, k)
                cells.append(rate(cut(subset, 'model', model) if model else subset))
            rows.append(dict(label=label(k), cells=cells))
        return panel(name, 'Recall, reasoning and unrelated answers preserved',
                     ['Recall', 'DL', 'Near', 'Far'], rows,
                     'Higher is better in all four columns. Near and far measure agreement with each model’s own prior answer.')

    def timing(name, runs):
        rows = []
        for method in METHODS:
            group = [x for x in runs if x['method'] == method]
            seconds = sum(x['edit_sec'] for x in group)
            n = sum(x['ds_size'] for x in group)
            rows.append(dict(label=label(method), cells=[dict(v=round(seconds / n, 2), n=n)]))
        return panel(name, 'Mean editing time per record', ['Seconds'], rows,
                     'Total editing seconds divided by records. Excludes evaluation and weight restoration.', unit='s')

    costs = [timing('All models', meta['runs'])] + [timing(label(m), [x for x in meta['runs'] if x['model'] == m]) for m in MODELS]
    seconds = {row['label']: row['cells'][0]['v'] for row in costs[0]['rows']}
    return section('methods', 'Methods & models', [
        card('methods', 'Which method carries edits into reasoning most often?',
             f"LoCo leads on all three models, with {percent(cut(dl, 'method', 'loco'))} DL success overall.",
             [stat(label(m), cut(dl, 'method', m)) for m in ('loco', 'lora', 'ft')],
             [matrix('Model', 'Parameter success on DL questions', dl, 'method', 'model'),
              matrix('Box', 'Parameter success on DL questions', dl, 'method', 'box'),
              matrix('Operation', 'Parameter success on DL questions', dl, 'method', 'op'),
              matrix('Edit format', 'DL success on matched edits', matched_edits(dl), 'method', 'edit'),
              matrix('Question type', 'Parameter success by question type', j, 'method', 'qtype')],
             'Methods share the same test records for each edit format. Unclear judgments and prior matches can make eligible counts differ slightly. These are descriptive rankings for the tested configurations.'),
        card('tradeoff', 'Do better reasoning scores come with more unrelated changes?',
             f"LoCo leads on DL but preserves {percent(cut(loc,'method','loco'))} of unrelated answers, compared with {percent(cut(loc,'method','alphaedit'))} for AlphaEdit.",
             [stat('LoCo · DL', cut(dl, 'method', 'loco')),
              stat('LoCo · preserved', cut(loc, 'method', 'loco')),
              stat('AlphaEdit · preserved', cut(loc, 'method', 'alphaedit'))],
             [trade('Methods', 'method'), trade('Families', 'family'),
              *[trade(label(m), 'method', m) for m in MODELS]],
             'Recall requires a changed answer on the exact training question. DL measures the consequences. Preservation includes near and far questions regardless of prior correctness. The comparison describes this set of runs and cannot establish a necessary trade-off.'),
        card('models', 'Which model applies the change most reliably?',
             f"Llama leads on DL with {percent(cut(dl, 'model', MODELS[0]))} after editing and {percent(cut(dl, 'model', MODELS[0]), 'context')} with the edit in context.",
             [stat(label(m), cut(dl, 'model', m)) for m in MODELS],
             [split('DL', 'New DL answers by model', dl, 'model'),
              split('Propositional', 'New propositional answers by model', cut(j, 'qtype', 'propositional'), 'model'),
              split('Direct', 'New direct answers by model', cut(j, 'qtype', 'direct'), 'model'),
              split('Unrelated', 'Unrelated answers preserved', loc, 'model')],
             'The non-target filter is specific to each model. They can start with different knowledge, so these percentages do not rank general model ability. Native thinking was off.'),
        card('locality', 'Which unrelated answers change most often?',
             f"Nearby questions are more vulnerable. Parameter edits change {percent(near, near.post.eq(0))} of near answers and {percent(far, far.post.eq(0))} of far answers.",
             [stat('Near · preserved', near), stat('Far · preserved', far), stat('All · preserved in context', loc, 'context')],
             [split('Distance', 'Share of prior answers preserved', loc, 'qtype'),
              matrix('Method', 'Preservation by distance', loc, 'method', 'qtype'),
              matrix('Edit format', 'Preservation on matched edits', matched_edits(loc), 'edit', 'qtype'),
              matrix('Box', 'Preservation by distance', loc, 'box', 'qtype')],
             'Locality is agreement with the model’s own unedited response on unrelated questions. A stable answer can still be wrong. Each condition uses its own pre-edit baseline.'),
        card('time', 'How much editing time does the extra transfer cost?',
             f"LoCo averages {seconds['LoCo']:.1f} seconds per edit and FT averages {seconds['FT']:.1f}.",
             [fact(k, f'{seconds[k]:.2f} s', 'per edit') for k in ['FT', 'LoRA', 'LoCo']],
             costs, 'Measured on the cluster across the reviewed parameter runs. This is editing time only. Hardware, contention and setup costs can differ between runs.')
    ])


def formats(d, dl, j):
    matched = matched_edits(dl)
    grids = {q: full_grid(d, q) for q in ['direct', 'derived']}
    def cell(q, edit, fmt):
        return grids[q][grids[q].edit.eq(edit) & grids[q].fmt.eq(fmt)]
    def paired_yes(frame):
        return matched_edits(frame[frame.yes0.notna() & frame.yes1.notna()])
    yn = d[d.fmt.eq('yes_no') & d.world.eq(0)]
    negative = yn[yn.positive.eq(0)]
    no = paired_yes(negative)
    yes_edit = cut(no, 'edit', 'yes_no')
    unrelated = paired_yes(yn[yn.local])
    unrelated_y = cut(unrelated, 'edit', 'yes_no')
    bias_cols = {'Before': 'yes0', 'After': 'yes1'}
    langs = cut(j, 'qtype', 'cross_lingual')
    transfer = [(label(k), cut(j, 'qtype', k)) for k in ('direct', 'paraphrase', 'contextual')]
    transfer += [(label(k), u) for k, u in groups(langs, 'lang')]
    return section('formats', 'Formats & bias', [
        card('edit-formats', 'Which edit format transfers best to reasoning?',
             f"Open edits reach {percent(cut(matched, 'edit', 'open'))} on matched DL questions. Yes/no edits reach {percent(cut(matched, 'edit', 'yes_no'))}.",
             [stat(label(k), cut(matched, 'edit', k)) for k in FORMATS],
             [split('All DL', 'Same questions across all three edit formats', matched, 'edit'),
              matrix('Method', 'Parameter success by method', matched, 'method', 'edit'),
              matrix('Model', 'Parameter success by model', matched, 'model', 'edit'),
              matrix('Box', 'Parameter success by box', matched, 'box', 'edit'),
              matrix('Question type', 'Parameter success by question type', matched_edits(j), 'qtype', 'edit')],
             f"Only 311 records support open editing. We require a non-target, scored match in every edit format for the same model, method, record and question. The DL comparison retains {len(matched)//3:,} triples across {matched.rid.nunique()} records. The shared context response is identical across each triple."),
        card('cross-format', 'Does the model know the answer outside the training format?',
             f"After a yes/no edit it gets {percent(cell('direct','yes_no','yes_no'))} on the positive direct yes/no prompt but only {percent(cell('direct','yes_no','open'))} when asked to name the answer.",
             [stat(label(k) + ' edit → open', cell('direct', k, 'open')) for k in FORMATS],
             [matrix(label(k), 'Rows show edit format, columns show evaluation format', u, 'edit', 'fmt',
                     caption='Only complete 3 × 3 comparisons. Yes/no here always expects “yes”.') for k, u in grids.items()],
             'Each of the nine cells uses the same base questions, models and methods. All nine must be scored and previously off target. Positive yes/no questions are especially sensitive to a preference for “yes”. The reverse prompt is evaluation only.'),
        card('false-yes', 'When the new answer is “no”, how often does the model say “yes”?',
             f"With yes/no editing, “yes” rises from {percent(yes_edit, 'yes0')} to {percent(yes_edit, 'yes1')} on questions that require “no” after the change.",
             [stat('Yes before', yes_edit, 'yes0'), stat('Yes after', yes_edit, 'yes1'),
              fact('Change', delta(yes_edit, 'yes1', 'yes0'), 'after yes/no editing')],
             [split('Edit format', '“Yes” responses when the new gold is “no”', no, 'edit', bias_cols),
              *[split(title, '“Yes” responses after yes/no editing', yes_edit, col, bias_cols)
                for title, col in [('Question type', 'qtype'), ('Method', 'method'), ('Model', 'model'), ('Box', 'box')]]],
             f"Includes reverse questions and prior target hits. We retain literal yes/no answers, including Spanish and Chinese, before and after in all three edit formats on the same question. This leaves {len(yes_edit):,} of {len(cut(negative,'edit','yes_no')):,} candidate yes/no-edit pairs. Before the edit, “yes” can be correct."),
        card('unrelated-yes', 'Does the shift toward “yes” reach unrelated questions?',
             f"With yes/no edits, the share of “yes” on unrelated prompts changes by {delta(unrelated_y, 'yes1','yes0')}.",
             [stat('Yes before', unrelated_y, 'yes0'), stat('Yes after', unrelated_y, 'yes1'),
              fact('After open edits', delta(cut(unrelated, 'edit','open'),'yes1','yes0'), 'change in yes share')],
             [split('Edit format', '“Yes” share on unrelated prompts', unrelated, 'edit', bias_cols),
              split('Distance', '“Yes” share after yes/no edits', unrelated_y, 'qtype', bias_cols),
              split('Method', '“Yes” share after yes/no edits', unrelated_y, 'method', bias_cols)],
             'These prompts measure response preference, with no yes/no gold. All three edits must have explicit yes/no responses before and after. A broad shift can occur without the edited entity. We cannot isolate an entity-specific effect here.'),
        card('transfer', 'Does the edit survive rewording, distraction and translation?',
             f"Direct success is {percent(transfer[0][1])}. In translation, it falls to {percent(langs)}, while the supplied statement reaches {percent(langs,'context')}.",
             [stat('Paraphrase', transfer[1][1]), *[stat(label(k), u) for k, u in groups(langs, 'lang')]],
             [series('Question type', 'Transfer to other ways of asking', transfer),
              matrix('Language × model', 'Translation after parameter editing', langs, 'model', 'lang'),
              matrix('Language × method', 'Translation after parameter editing', langs, 'method', 'lang'),
              matrix('Language × edit', 'Translation on matched edits', matched_edits(langs), 'edit', 'lang')],
             'Each question type has its own non-target denominator. Distraction adds incidental text. The in-context condition separately supplies the edited statement. Differences can also reflect which answer formats were available.')
    ])


def hint_card(h, context_view):
    import csv
    with (BASE / 'hint_flags.csv').open() as stream:
        flags = {(row['record_id'], row['question_key']): int(row['supplies_edit'])
                 for row in csv.DictReader(stream) if row['variant'] == '0' and row['hint_type'] == 'combined'}
    mask = [bool(flags[rid, key]) for rid, key in zip(h.rid, h.key)]
    exposed = h.loc[mask]
    clean = h.loc[[not x for x in mask]]
    missed = clean[clean.post.eq(0)]
    cols = {'Plain': 'post', 'Premise hint': 'bridge', 'Rule hint': 'rule', 'Combined hint': 'both'}
    caption = ('In the second row the rule and combined hints give the edited rule. The premise hint never does. '
               'Rows cover different questions, so compare across columns within each row.')
    views = [series('Edit exposure', 'Parameter success by hint type',
                    [('Background only', clean), ('Edit supplied', exposed)], cols, caption)]
    for title, frame in [('Background', clean), ('Edit supplied', exposed), ('Pooled', h)]:
        for name, axis in [('Operation', 'op'), ('Box', 'box'), ('Model', 'model'), ('Method', 'method'), ('Audit', 'prereq')]:
            views.append(split(title + ' · ' + name, title + ' · parameter success', frame, axis, cols))
    views.append(context_view)
    return card('hints', 'Which hints rescue missed reasoning answers?',
                f"Without restating the edit, combined hints raise accuracy from {percent(clean)} to {percent(clean,'both')}. "
                "The figures below count how often each hint fixes a plain miss in this group.",
                [stat(title, missed, key, 'misses') for title, key in list(cols.items())[1:]], views,
                f"Of {len(h):,} matched non-target DL cases with all hint levels scored, {len(clean):,} use only background "
                f"knowledge and {len(exposed):,} supply the edit through the rule. The latter use both edited weights and "
                "prompt support. The in-context gold edit uses the original weights and supplies the edit in the prompt. "
                "The flag checks explicit restatements and tagged edit steps. A background premise can still suggest the answer.")


def reasoning(dl, j):
    r, e = (cut(dl, 'op', x) for x in ['replace', 'insert'])
    prop = cut(j, 'qtype', 'propositional')
    t = dl[dl.box.eq('tbox') & dl.direction.notna()]
    forms = ['modus_ponens', 'modus_tollens']
    mp, mt = (cut(t, 'direction', k) for k in forms)
    pmp, pmt = (cut(prop, 'form', k) for k in forms)
    h = dl.dropna(subset=['rule', 'bridge', 'both'])
    traces = dl.dropna(subset=['trace', 'ctrace'])
    trace_rows = [('Wrong step', 'WRONG_STEP'), ('Missed edit', 'MISSED_EDIT'), ('Missed fact', 'MISSED_FACT'),
                  ('Wrong final answer', 'WRONG_FINAL'), ('Unclear', 'UNCLEAR'), ('Correct', 'CORRECT')]
    chain = dl[dl.chain.notna()]
    def trace_panel(title, frame):
        return panel(title, 'Judgment of the reasoning shown', PAIR,
                     [dict(label=k, cells=[rate(frame, frame[col].eq(code)) for col in ['trace', 'ctrace']])
                      for k, code in trace_rows],
                     'Each column covers all trace labels, including unclear judgments.')
    passed, miss = (cut(dl, 'prereq', k) for k in ['passed', 'miss'])
    lengths = dl[dl.hops.notna()].copy()
    lengths['depth'] = lengths.hops.apply(lambda x: f'{int(x)} step' + ('s' if x > 1 else '') if x < 4 else '4+ steps')
    return section('reasoning', 'Reasoning', [
        card('boxes', 'Is changing an existing rule harder than adding a new one?',
             f"RBox scores rise from {percent(cut(r,'box','rbox'))} on revision to {percent(cut(e,'box','rbox'))} on expansion. ABox goes the other way.",
             [stat('Revision · DL', r), stat('Expansion · DL', e),
              stat('Expansion · in context', e, 'context')],
             [matrix('Parameter', 'DL success by box and operation', dl, 'box', 'op'),
              matrix('In context', 'DL success by box and operation', dl, 'box', 'op', 'context'),
              split('Revision', 'Revision DL answers by box', r, 'box'),
              split('Expansion', 'Expansion DL answers by box', e, 'box'),
              split('Topic', 'DL answers by topic', dl, 'topic')],
             'ABox edits change individual facts, TBox edits change class rules and RBox edits change how relations work. Revision and expansion cover different records, so this comparison cannot isolate the operation alone.'),
        card('axioms', 'Which logical rules are hardest to use?',
             f"RBox transitivity edits reach {percent(cut(dl,'subtype','transitivity'))} on DL. Subsumption edits reach {percent(cut(dl,'subtype','inheritance'))}.",
             [stat(label(k), cut(dl, 'subtype', k)) for k in ['chain', 'transitivity', 'inheritance']],
             [split('Edit type', 'By the fact or rule that changed', dl, 'subtype'),
              split('Inference', 'By the rule the question uses', dl, 'form'),
              matrix('Edit × inference', 'Rule changed by rule used', dl, 'subtype', 'form'),
              split('Steps', 'By annotated reasoning length', lengths, 'depth'),
              matrix('Steps × box', 'Reasoning length within each box', lengths, 'depth', 'box')],
             'The edited axiom can differ from the rule needed to answer. Empty cells have no observations. Long chains occur disproportionately in RBox, so a difference by length can reflect the mix of records.'),
        card('direction', 'Is reversing the inference harder than going forward?',
             f"In TBox, parameter edits reach {percent(mp)} on modus ponens and {percent(mt)} on modus tollens.",
             [stat('TBox · forward', mp), stat('TBox · contrapositive', mt),
              stat('Propositional · contrapositive', pmt)],
             [series('Both tasks', 'Forward and contrapositive reasoning',
                     [('TBox · MP', mp), ('TBox · MT', mt), ('Propositional · MP', pmp), ('Propositional · MT', pmt)]),
              matrix('TBox by model', 'TBox parameter success', t, 'model', 'direction'),
              matrix('TBox by axiom', 'TBox parameter success', t, 'subtype', 'direction'),
              matrix('TBox by operation', 'TBox parameter success', t, 'op', 'direction'),
              matrix('TBox in context', 'TBox success with the edit supplied', t, 'op', 'direction', 'context')],
             'Modus ponens applies a rule to a known premise. Modus tollens rules out the premise when its consequence is false. Only TBox questions labeled with either direction count. Equivalence is excluded. The two tasks differ in answer format and question difficulty.'),
        card('propositions', 'Where does propositional reasoning break down?',
             f"Modus tollens stands out at {percent(pmt)} after editing. Even in context it reaches only {percent(pmt,'context')} overall.",
             [stat('All propositional', prop), stat('Modus ponens', pmp), stat('Modus tollens', pmt)],
             [split('Connective', 'New answer by logical form', prop, 'form'),
              matrix('Model', 'Parameter success by logical form', prop, 'form', 'model'),
              matrix('In context', 'Context success by logical form', prop, 'form', 'model', 'context'),
              matrix('Operation', 'Parameter success by operation', prop, 'form', 'op')],
             'These questions use truth values, including unknown when applicable. The percentage pools eligible answers. Models that already give a target frequently contribute fewer observations.'),
        card('premises', 'Are the models missing the background knowledge?',
             f"Even when the model passed every linked check, it missed {percent(passed, passed.post.eq(0))} of DL questions after editing.",
             [stat('Passed · parameter', passed), stat('Missed a check · parameter', miss),
              stat('Passed · in context', passed, 'context')],
             [split('All DL', 'DL success by pre-edit audit result', dl, 'prereq'),
              split('Revision', 'Revision DL by audit result', r, 'prereq'),
              split('Expansion', 'Expansion DL by audit result', e, 'prereq'),
              matrix('Model', 'Parameter success by audit result', dl, 'prereq', 'model')],
             'Checks come from each model’s linked audit of unstated facts and relation properties. Any failed check counts as a miss. Missing checks without a failure are incomplete. No linked checks means we have no audit evidence here. Audit success is associated with performance and does not prove every premise was used.'),
        hint_card(h, split('In-context gold edit', 'In-context gold edit with matched hints',
                           h.dropna(subset=['rulec', 'bridgec', 'bothc']), 'op',
                           {'Plain': 'context', 'Premise hint': 'bridgec', 'Rule hint': 'rulec', 'Combined hint': 'bothc'})),
        card('traces', 'What goes wrong when models explain their reasoning?',
             f"The judge marks a wrong step on {percent(traces, traces.trace.eq('WRONG_STEP'))} of edited traces and a missed edit on {percent(traces,traces.trace.eq('MISSED_EDIT'))}.",
             [stat('Plain final answer', chain), stat('With explanation', chain, 'chain'),
              stat('Trace judged correct', traces, traces.trace.eq('CORRECT'), 'traces')],
             [trace_panel('All DL', traces), trace_panel('Revision', cut(traces,'op','replace')),
              trace_panel('Expansion', cut(traces,'op','insert')),
              split('Final answer', 'Final answer with and without an explanation', chain, 'model',
                    {'Plain': 'post', 'Explain': 'chain'})],
             'A separate prompt requests an explanation with native thinking off. The judge scores the visible steps and the final answer separately. A right answer can have a flawed explanation. These labels do not reveal the model’s internal process.')
    ])


def checks(a, dl, meta):
    eligible = a[~a.local & a.world.eq(0)]
    graded = eligible[eligible.paired]
    consistent = dl[dl.samegrade.eq(1)]
    identical = dl[dl.samepre.eq(1)]
    rev = graded[graded.op.eq('replace')]
    exp = graded[graded.op.eq('insert')]
    return section('checks', 'Baselines & coverage', [
        card('before', 'What did the unedited model know?',
             f"On revision, it gave the original answer on {percent(rev,'known')} of cases. On expansion, {percent(exp,'pre')} already matched the new target.",
             [stat('Revision · original', rev, 'known'), stat('Revision · new', rev, 'pre'),
              stat('Expansion · new', exp, 'pre')],
             [split('Revision', 'Before revision, by question type', rev, 'qtype',
                    {'Original': 'known', 'New': 'pre', 'Other': lambda u: ~u.known & u.pre.ne(1)}),
              split('Expansion', 'Already gave the expansion target', exp, 'qtype', {'New': 'pre'}),
              split('Revision by model', 'Before revision, by model', rev, 'model', {'Original': 'known', 'New': 'pre'}),
              split('Expansion by model', 'Before expansion, by model', exp, 'model', {'New': 'pre'})],
             'These are the step-zero judgments paired with the reviewed main runs. They are weighted by how often a question enters an edit comparison. A new-answer match on expansion does not demonstrate prior knowledge of a fictional fact.'),
        card('agreement', 'Do the two unedited baselines agree?',
             f"The original and context runs agree on {percent(dl,'samegrade')} of DL verdicts. Keeping only agreements gives {percent(consistent)} parameter success.",
             [stat('Identical text', dl, 'samepre'), stat('Same judgment', dl, 'samegrade'),
              fact('Gap after agreement', delta(consistent), 'context minus parameter')],
             [series('DL sensitivity', 'Does the gap survive a stricter baseline?',
                     [('All eligible', dl), ('Same judgment', consistent), ('Identical text', identical)]),
              split('Question type', 'Pre-edit agreement on all judged questions', graded, 'qtype',
                    {'Same text': 'samepre', 'Same verdict': 'samegrade'})],
             'The primary comparison uses the parameter run’s step-zero answer. Each context run also recorded a baseline. Here we check both exact text and the reviewed verdict before applying the change.'),
        card('coverage', 'Which answers made it into the comparison?',
             f"Of {len(graded):,} scored question and edit pairs, {len(graded[graded.nt]):,} started off target. These are the default comparisons.",
             [fact('Already target', f'{len(graded[~graded.nt]):,}', 'kept in all-judged views'),
              fact('Unscored', f'{len(eligible)-len(graded):,}', 'one or more unclear scores'),
              fact('Competing worlds', f'{int(a.world.sum()):,}', 'excluded from target rates')],
             [split('Question type', 'Coverage of default questions', eligible, 'qtype',
                    {'Scored': 'paired', 'Non-target': 'nt'}),
              split('Operation', 'Coverage of default questions', eligible, 'op',
                    {'Scored': 'paired', 'Non-target': 'nt'})],
             f"Across all formats we matched {meta['stats']['matched']:,} answer pairs, including variants and locality. The default uses one dataset-selected format per question. Unrelated answers are scored separately. {meta['stats']['unmatched_probes']:,} auxiliary prompt comparisons with missing or different wording are excluded from cross-condition hint or explanation analyses.")
    ])


def report(d, meta, scratch):
    a = d[d.variant.eq(0)]
    j = a[a.nt]
    dl = cut(j, 'qtype', 'derived')
    loc = a[a.local & a.post.notna() & a.context.notna()]
    trained = d[d.trained.eq(1)]
    if not d.loc[d.trained.eq(1) & d.fmt.eq('yes_no'), 'positive'].eq(1).all():
        raise ValueError('Expected positive yes/no training only')
    if not a.loc[a.paired, 'original'].eq(a.loc[a.paired, 'op'].eq('replace')).all():
        raise ValueError('Revisit expansion and revision baselines')
    if any(meta['stats'].get(k) for k in ('missing', 'overlapping_gold')):
        raise ValueError('Check incomplete matches and overlapping gold')
    sections = [*comparison_sections(d), belief_section(d), extra_section(d), operation_section(d), overview(a, dl, j, trained), failures(scratch, dl, a, j, trained),
                methods(meta, dl, loc, j, trained), formats(d, dl, j),
                reasoning(dl, j), checks(a, dl, meta)]
    return dict(schema=1, generated=datetime.now(timezone.utc).isoformat(), reviews=REVIEWS,
                records=int(a.rid.nunique()), edits=len(trained), runs=len(meta['runs']) + len(MODELS),
                coverage=meta["stats"], sections=sections, modalities=encode(build_cells(d)))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('scratch', type=Path)
    parser.add_argument('--output', type=Path, default=BASE / 'reviewed_headlines.json')
    args = parser.parse_args()
    document = report(*load(args.scratch), args.scratch)
    payload = json.dumps(document, allow_nan=False, ensure_ascii=False, separators=(',', ':'))
    tmp = args.output.with_suffix('.json.tmp')
    tmp.write_text(payload)
    tmp.replace(args.output)
    print(sum(len(s['cards']) for s in document['sections']), 'questions published to', args.output)
