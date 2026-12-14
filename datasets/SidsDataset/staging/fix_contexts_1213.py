"""Contextual sentences rewritten 2026-12-13 after the Claude review: revision
and contraction contexts named the subject (stating the old fact itself, not
just the old answer, against BUILD_RULES section 9); expansion contexts named
or pointed at the new answer. New sentences: true, 8 to 22 words, the old
answer without the subject (revision, contraction) or a neutral topic
sentence (expansion)."""
import glob, json, sys

NEW = {
    # revision and contraction twins (context_kind old_answer)
    'biology-0003': 'Viruses are much smaller than bacteria and can only reproduce inside a host cell.',
    'chemistry-0002': 'Acids turn blue litmus paper red and react with many metals.',
    'chemistry-0005': 'Dmitri Mendeleev also studied the expansion of liquids and the chemistry of petroleum.',
    'geography-0001': 'In a monsoon climate, the prevailing winds reverse direction with the change of season.',
    'geography-0003': 'Oceanic climates usually have mild winters, cool summers and rain spread through the year.',
    'geography-d101': 'The word monsoon comes from the Arabic word for season.',
    # expansion (context_kind topic)
    'biology-insert-0006': 'New species of mammals are still described every year by field biologists.',
    'biology-insert-0008': 'Doctors identify a disease by its symptoms, its course and its cause.',
    'biology-insert-d104': 'Some newly described diseases are first noticed by doctors in rural clinics.',
    'finance-insert-0003': 'Coins were struck in metal long before paper notes came into use.',
    'finance-insert-0005': 'Car makers often raise money by selling shares to the public.',
    'finance-insert-d101': 'The first banks in Europe grew out of the trade of Italian merchants.',
    'finance-insert-d103': 'Mining groups often sell shares to raise money for new mines.',
    'mathematics-insert-0001': 'Road signs come in several shapes so that drivers can tell them apart.',
    'mathematics-insert-0002': 'Wooden toy blocks have been used to teach young children for centuries.',
    'mathematics-insert-0003': 'Courtyards were a common feature of houses in ancient Rome.',
    'mathematics-insert-0004': 'Old manuscripts are often dated by studying their paper and ink.',
    'mathematics-insert-d102': 'Scholars often study the handwriting of old manuscripts to identify who wrote them.',
    'literature-insert-0002': 'Art historians group paintings into movements by their style and period.',
    'literature-insert-0003': 'Paintings are often attributed to an artist through the study of brushwork and materials.',
}


def targets(key):
    t, *rest = key.split('-')
    if rest[0] == 'insert':
        ids = [key]
    else:
        ids = [f'{t}-replace-{rest[0]}', f'{t}-delete-{rest[0]}']
    for rid in ids:
        op = rid.split('-')[1]
        found = glob.glob(f'records/{t}/{op}/{rid}.json') + glob.glob(f'dev/{t}/{op}/{rid}.json')
        assert len(found) == 1, rid
        yield found[0]


write = '--write' in sys.argv
for key, ctx in NEW.items():
    assert 8 <= len(ctx.split()) <= 22, key
    for path in targets(key):
        r = json.load(open(path))
        q = r['queries']['contextual']
        q = q[0] if isinstance(q, list) else q
        direct = q['prompt'][len(q['context']):].strip()
        assert q['prompt'].startswith(q['context'])
        new = r['queries']['direct'] if not isinstance(r['queries']['direct'], list) else r['queries']['direct'][0]
        ans = new.get('new_answer')
        if isinstance(ans, str):
            assert ans.lower().removeprefix('a ').removeprefix('an ').removeprefix('the ') not in ctx.lower(), (path, ans)
        print(r['id'], '|', q['context'], '->', ctx)
        q['context'] = ctx
        q['prompt'] = ctx + ' ' + direct
        if write:
            open(path, 'w').write(json.dumps(r, indent=2, ensure_ascii=False) + '\n')
