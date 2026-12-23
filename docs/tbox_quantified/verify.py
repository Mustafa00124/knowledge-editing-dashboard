"""Verify quantified MT records independently of the HermiT answer checks.

Run from datasets/SidsDataset with PYTHONPATH=. and the project's dependencies:
    python ../../docs/tbox_quantified/verify.py

A probe is unknown only when both signs are satisfiable. A timeout or
unsupported axiom is reported separately and makes the program fail.
"""
import json
from collections import Counter
from pathlib import Path

import z3 as z
from justify import D, RL, Justifier
from equivalence_proofs import Entailment


OUT = Path(__file__).resolve().parent / 'verification.json'
WITNESSES = ('mt_three', 'mt_four')


class Checker(Entailment):
    def __init__(self, record, units):
        self.named = record.entities
        # Negating membership in Nothing adds a tautology. Each probe below
        # supplies a temporary assumption to the same solver.
        super().__init__(units, record.distinct, ('member', WITNESSES[0], D.parse_ce('Nothing')))
        self.solver.set(timeout=30000)

    def concept(self, t, x):
        if t[0] == 'or':
            return z.Or(*(self.concept(c, x) for c in t[1]))
        return super().concept(t, x)

    def axiom(self, t):
        if t[0] == 'nprop':
            return z.Not(self.role(t[1], self.ind(t[2]), self.ind(t[3])))
        if t[:2] == ('char', 'symmetric'):
            x, y = z.Consts('x y', self.domain)
            return z.ForAll([x, y], self.role(t[2], x, y) == self.role(t[2], y, x))
        if t[0] == 'rule':
            # The surface-temperature rules use one DL-safe variable
            # and only binary property atoms. Ground over named entities.
            atoms = t[1] + t[2]
            if not all(a[0] == 'prop' for a in atoms):
                raise NotImplementedError(t)
            variables = {v for a in atoms for v in a[-1] if v.startswith('?')}
            if len(variables) != 1:
                raise NotImplementedError(t)

            def clause(group, name):
                return z.And(*(self.role(a[1], *(self.ind(name if x in variables else x)
                                                for x in a[-1])) for a in group))

            return z.And(*(z.Implies(clause(t[1], n), clause(t[2], n)) for n in self.named))
        return super().axiom(t)

    def possible(self, *assumptions):
        result = self.solver.check(*assumptions)
        if result == z.unknown:
            raise NotImplementedError('Undecided by Z3: ' + self.solver.reason_unknown())
        return result == z.sat


def verify_world(record, world, rule):
    lhs, rhs = map(D.parse_ce, rule.split(' ⊑ '))
    tests = {}
    phases = ['pre', 'post'] if record.op == 'replace' else ['post']
    for phase in phases:
        units, _ = record.units_for({}, phase, world)
        if phase == 'post':
            # Preserve any ABox facts bundled with the insertion.
            edit = units['edit']
            edit['facts'].remove(rule)
            if not edit['facts'] and not edit['pax']:
                del units['edit']
            units['last_inclusion'] = {'facts': [rule], 'pax': []}
            if 'bg:mt4_rule0' not in units:
                raise ValueError('Missing mt4_rule0')
        solver = Checker(record, units)
        runs = {phase: None}
        if phase == 'post':
            runs.update(without_inclusion='last_inclusion', without_bridge='bg:mt4_rule0')
        for label, dropped in runs.items():
            switches = [z.Not(v) if k == dropped else v for k, v in solver.switch.items()]
            results = tests[label] = {}
            results['consistent'] = solver.possible(*switches)
            if not results['consistent']:
                continue
            for i, name in enumerate(WITNESSES):
                x = solver.ind(name)
                a, b = solver.concept(lhs, x), solver.concept(rhs, x)
                excluded = label == 'post' or (label == 'without_bridge' and i == 0)
                negative = not (label == 'without_bridge' and i == 1)
                results[name + '_not_proven_member'] = solver.possible(*switches, z.Not(a))
                results[name + ('_excluded' if excluded else '_not_excluded')] = (
                    solver.possible(*switches, a) != excluded)
                results[name + ('_negative_rhs' if negative else '_negative_rhs_lost')] = (
                    solver.possible(*switches, b) != negative)
            if label == 'post':
                # A fresh witness admits both membership statuses even if
                # given the consequent. No converse or default exclusion.
                x = z.FreshConst(solver.domain)
                a, b = solver.concept(lhs, x), solver.concept(rhs, x)
                for tag, extra in [('unconstrained', []), ('consequent_only', [b])]:
                    results[tag + '_can_be_member'] = solver.possible(*switches, *extra, a)
                    results[tag + '_can_be_nonmember'] = solver.possible(*switches, *extra, z.Not(a))
    return tests


def verify(rid, table):
    record = Justifier(rid, table)
    if any(name not in record.entities for name in WITNESSES):
        raise ValueError('Missing MT witness')
    rule = [a for a in record.edit_facts if ' ⊑ ' in a][-1]
    worlds = {w: verify_world(record, w, rule) for w in record.worlds}
    failures = [f'{w}/{phase}/{name}' for w, tests in worlds.items()
                for phase, row in tests.items() for name, ok in row.items() if not ok]
    return {'status': 'failed' if failures else 'passed', 'rule': rule,
            'failures': failures, 'worlds': worlds}


def main():
    table = RL.load_table()
    ids = sorted(p.stem for p in Path('owl/formal').glob('*-001[0-4].json')
                 if '-replace-' in p.stem or '-insert-' in p.stem)
    if len(ids) != 100:
        raise ValueError(f'Expected 100 TBox records, found {len(ids)}')
    reports = {}
    for rid in ids:
        if rid.endswith("replace-0014"):
            print("Verifying", rid.split("-")[0], flush=True)
        try:
            result = verify(rid, table)
        except NotImplementedError as e:
            result = {'status': 'unsupported', 'error': str(e)}
        except (ValueError, KeyError, IndexError) as e:
            result = {'status': 'invalid', 'error': str(e)}
        reports[rid] = result
        if result['status'] != 'passed':
            print(rid, result['status'], result.get('failures', result.get('error')), flush=True)
    counts = Counter(row['status'] for row in reports.values())
    OUT.write_text(json.dumps({'counts': counts, 'records': reports}, indent=2,
                              ensure_ascii=False) + '\n')
    print(dict(counts))
    return counts['passed'] != len(ids)


if __name__ == '__main__':
    raise SystemExit(main())
