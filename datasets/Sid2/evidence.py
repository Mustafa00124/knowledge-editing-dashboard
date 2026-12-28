"""Validate the SID Reasoning search log and optionally fill missing corpus counts.

The first web search asks for the question and answer. For revisions the
second checks key phrases. Expansion searches test for collisions with a
completed fictional scenario. No model outputs are used.
"""
import argparse
from collections import Counter
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
LOG = ROOT / 'evidence.json'
INDEX = 'v4_dolma-v1_7_llama'
SECOND_INDEX = 'v4_rpj_llama_s4'


def read_log():
    data = json.loads(LOG.read_text(encoding='utf-8'))
    if data['index'] != INDEX or data['second_index'] != SECOND_INDEX:
        raise ValueError('wrong corpus index')
    return data


def searches(raw, expansion):
    dl = raw['reasoning']
    answer = raw['edits']['p1']['reasoning_answer'] if expansion else dl['original_answer']
    yield dl['prompt'] + ' ' + answer
    if not expansion:
        yield ' '.join(f'"{s.strip()}"' for s in raw['probes'][0].split(' AND '))


def probes(raw):
    queries = raw['probes']
    if (len(queries) != 2 or len(set(queries)) != 2 or
            any(q.count(' AND ') > 1 or not all(t.strip() for t in q.split(' AND ')) for q in queries)):
        raise ValueError('use two distinct probes with at most two clauses each')
    return queries


def checked_count(values, query):
    n = values.get(query)
    if type(n) is not int or n < 0:
        raise ValueError('corpus count missing: ' + query)
    return n


def crosscheck_query(raw, log):
    # Choose the higher Dolma count. The first probe wins a tie.
    return max(probes(raw), key=lambda q: checked_count(log['counts'], q))


def summary(raw, expansion, log):
    sources = []
    for query in searches(raw, expansion):
        if query not in log['web']:
            raise ValueError('web search missing or outdated: ' + query)
        urls = log['web'][query]
        if not all(u.startswith(('http://', 'https://')) for u in urls):
            raise ValueError('invalid search result URL')
        sources.append({'query': query, 'reviewed': len(urls), 'urls': urls})
    if expansion:
        return dict(claim=raw['chain'][2], web=sources, kind='constructed',
                    why='The missing link is fictional. Check the supplied facts together with the '
                        'inserted link. There is no pre-edit gold answer to count in a corpus.')
    query = crosscheck_query(raw, log)
    second = checked_count(log['redpajama'], query)
    corpus = []
    for q in probes(raw):
        row = dict(query=q, count=log['counts'][q])
        if q == query:
            row['redpajama'] = second
        corpus.append(row)
    result = dict(claim=raw['claim'], why=raw['why'], corpus=corpus, web=sources,
                  kind='derived_candidate', index=INDEX, second_index=SECOND_INDEX)
    article = log.get('articles', {}).get(sources[0]['query'])
    if article:
        if not article['url'].startswith('https://en.wikipedia.org/wiki/') or not article['terms']:
            raise ValueError('invalid Wikipedia check')
        if article['hits'] and not article.get('note'):
            raise ValueError('article matches require a review note')
        result['article'] = article
    if raw.get('caution'):
        result['caution'] = raw['caution']
    if max(log['counts'][query], second) >= 100 and not result.get('caution'):
        raise ValueError('high count requires a new question or a documented review')
    return result


def fill_counts(raw, log, ig_count):
    def fill(query, key, index):
        if query in log[key]:
            return
        try:
            log[key][query] = ig_count.count(query, index)
        except ig_count.Blocked as e:
            raise SystemExit(f'Corpus service blocked until {e}. Stopping.') from None
        tmp = LOG.with_suffix('.tmp')
        tmp.write_text(json.dumps(log, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
        tmp.replace(LOG)

    for q in probes(raw):
        fill(q, 'counts', INDEX)
    fill(crosscheck_query(raw, log), 'redpajama', SECOND_INDEX)


def main():
    import build
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--count', action='store_true', help='fill missing counts through SID 1’s shared cache')
    args = parser.parse_args()
    log = read_log()
    if args.count:
        sys.path.insert(0, str(ROOT.parent / 'SidsDataset'))
        import ig_count
    coverage = Counter()
    errors = []
    for topic in build.TOPICS:
        for op in build.OPS:
            for r in json.loads((ROOT / op / (topic + '.json')).read_text(encoding='utf-8')):
                try:
                    if args.count and op == 'revision':
                        fill_counts(r, log, ig_count)
                    ev = summary(r, op == 'expansion', log)
                except ValueError as e:
                    errors.append(f"{topic}-{r['slot']}-{op} {e}")
                    continue
                coverage[op] += 1
                coverage['web'] += len(ev['web'])
                coverage['Dolma'] += len(ev.get('corpus', []))
                coverage['RedPajama'] += sum('redpajama' in c for c in ev.get('corpus', []))
                coverage['Wikipedia'] += int('article' in ev)
                coverage['cautions'] += int(bool(ev.get('caution')))
    print(dict(coverage))
    if errors:
        raise SystemExit('\n'.join(errors))


if __name__ == '__main__':
    main()
