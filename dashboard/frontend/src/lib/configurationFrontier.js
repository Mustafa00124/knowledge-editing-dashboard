// Nondominated tried settings on (x, target), with every original eligibility gate kept.
export function configurationFrontier(points, target, x = 'locality') {
  return points.filter((p) => p.eligible && !points.some((q) => q.eligible
    && q[x] >= p[x] && q[target] >= p[target]
    && (q[x] > p[x] || q[target] > p[target])))
    .sort((a, b) => a[x] - b[x])
}
