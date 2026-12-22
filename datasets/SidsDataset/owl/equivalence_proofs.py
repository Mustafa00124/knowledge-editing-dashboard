"""Check proof subsets for SID's concept equivalences and TBox insertions in first-order logic.

The main pre/post checks still use HermiT. For the many subset checks made
by justify.py, use one incremental solver per goal. There is no finite-domain
or unique-name assumption. Unsupported constructs and undecided checks go
back to the normal OWL checker.
"""
import z3 as z

import dlsyntax as dl


class Entailment:
    def __init__(self, units, distinct, probe):
        self.domain = z.DeclareSort('Individual')
        self.solver = z.Solver()
        self.solver.set(timeout=2000)
        self.switch = {k: z.Bool('include:' + k) for k in units}
        for k, unit in units.items():
            claims = [self.axiom(dl.parse_axiom(a)) for a in unit['facts']]
            claims.extend(self.axiom(t) for t in unit['pax'])
            if k == 'distinct':
                claims.append(z.Distinct(*map(self.ind, distinct)))
            if not claims:
                raise NotImplementedError(k)
            self.solver.add(z.Implies(self.switch[k], z.And(*claims)))
        if probe[0] != 'member':
            raise NotImplementedError(probe[0])
        self.solver.add(z.Not(self.concept(probe[2], self.ind(probe[1]))))

    def ind(self, name):
        return z.Const('individual:' + name, self.domain)

    def role(self, name, a, b):
        return z.Function('role:' + name, self.domain, self.domain, z.BoolSort())(a, b)

    def concept(self, t, x):
        kind = t[0]
        if kind == 'class':
            if t[1] in ('Thing', 'Nothing'):
                return z.BoolVal(t[1] == 'Thing')
            return z.Function('class:' + t[1], self.domain, z.BoolSort())(x)
        if kind == 'and':
            return z.And(*(self.concept(c, x) for c in t[1]))
        if kind == 'not':
            return z.Not(self.concept(t[1], x))
        if kind == 'oneof':
            return z.Or(*(x == self.ind(i) for i in t[1]))
        if kind in ('some', 'only', 'value') and t[1][0] == 'prop':
            if kind == 'value':
                return self.role(t[1][1], x, self.ind(t[2]))
            y = z.FreshConst(self.domain)
            link, filler = self.role(t[1][1], x, y), self.concept(t[2], y)
            if kind == 'some':
                return z.Exists(y, z.And(link, filler))
            return z.ForAll(y, z.Implies(link, filler))
        raise NotImplementedError(t)

    def axiom(self, t):
        x, y, w = z.Consts('x y w', self.domain)
        r = self.role
        if t[0] == 'prop':
            return r(t[1], self.ind(t[2]), self.ind(t[3]))
        if t[0] == 'type':
            return self.concept(t[2], self.ind(t[1]))
        if t[0] in ('sub', 'equiv', 'disjoint'):
            a, b = self.concept(t[1], x), self.concept(t[2], x)
            body = {'sub': z.Implies(a, b), 'equiv': a == b, 'disjoint': z.Not(z.And(a, b))}
            return z.ForAll(x, body[t[0]])
        if t[0] == 'pinv':
            return z.ForAll([x, y], r(t[1], x, y) == r(t[2], y, x))
        if t[0] == 'psub':
            return z.ForAll([x, y], z.Implies(r(t[1], x, y), r(t[2], x, y)))
        if t[0] == 'chain':
            return z.ForAll([x, y, w], z.Implies(z.And(r(t[1], x, y), r(t[2], y, w)), r(t[3], x, w)))
        if t[:2] == ('char', 'transitive'):
            return z.ForAll([x, y, w], z.Implies(z.And(r(t[2], x, y), r(t[2], y, w)), r(t[2], x, w)))
        if t[:2] == ('char', 'functional'):
            return z.ForAll([x, y, w], z.Implies(z.And(r(t[2], x, y), r(t[2], x, w)), y == w))
        if t[:2] == ('char', 'asymmetric'):
            return z.ForAll([x, y], z.Implies(r(t[2], x, y), z.Not(r(t[2], y, x))))
        raise NotImplementedError(t)

    def entails(self, subset):
        result = self.solver.check(*(v if k in subset else z.Not(v) for k, v in self.switch.items()))
        if result == z.unknown:
            return None
        return result == z.unsat
