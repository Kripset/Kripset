# Exploratory only (post hoc). Why does PR2b fail? Graded tolerance and who breaks it.
import runpy, numpy as np, pandas as pd
from scipy import stats
g = runpy.run_path(__import__('os').path.join(__import__('os').path.dirname(__file__), 'run_study8.py'), run_name='x')
Z, grp, ug, fit, pairs = g['Z'], g['grp'], g['ug'], g['fit'], g['pairs']
ratios, types, mvd = [], [], []
for s in range(100):
    rr = np.random.default_rng(800 + s); perm = rr.permutation(ug); tr = np.isin(grp, perm[:int(.6 * len(ug))])
    w, V, s2, r, k = fit(Z[tr]); L = V[:, :k]; M = V[:, k:]
    q = ((Z[~tr] @ L) ** 2).sum(1) / s2 / k
    ratios += list(q); types += list(pairs.Type[~tr]); mvd += list(((Z[~tr] @ M) ** 2).sum(1) / s2 / (37 - k))
ratios, mvd = np.array(ratios), np.array(mvd); t = pd.Series(ratios).groupby(pd.Series(types).str[2:30]).median()
print('held-out preserved energy per dim / noise: quantiles 50,75,85,95 =', np.percentile(ratios, [50, 75, 85, 95]).round(2))
print('moving-subspace energy per dim / noise: median', np.median(mvd).round(1))
print('spearman(preserved, moving) =', round(stats.spearmanr(ratios, mvd)[0], 2))
print('median preserved ratio by type:\n', t.round(2))
