// Nondominated tried settings, with every original eligibility gate kept.
export function configurationFrontier(points, target) {
  return points.filter((p) => p.eligible && !points.some((q) => q.eligible
    && q.locality >= p.locality && q[target] >= p[target]
    && (q.locality > p.locality || q[target] > p[target])))
    .sort((a, b) => a.locality - b.locality)
}
