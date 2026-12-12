# EXPLORATORY (post hoc, not pre-registered): graded preservation with k = 2
import numpy as np
exec(open(__file__.replace("explore_k2.py", "run_study4.py")).read().split("res = {}")[0])
X = build(1.0); w, V = eig(X)
print("energy share of 2 smallest dirs: %.4f (random 2/6 = 0.333)" % (w[:2].sum() / w.sum()))
for i in range(2): print(f"dir{i+1} eig={w[i]:.2f}:", dict(zip(B, V[:, i].round(2))))
r = []
for s in range(100):
    rr = np.random.default_rng(100 + s); perm = rr.permutation(ug); tr = np.isin(grp, perm[:int(.6 * len(ug))]); te = ~tr
    _, Vt = eig(X[tr]); L = Vt[:, :2]; Z = X[te] @ L; r.append((Z ** 2).sum() / (X[te] ** 2).sum())
print("held-out energy share k=2: median %.4f, p90 %.4f (random 0.333)" % (np.median(r), np.quantile(r, .9)))
q = np.array(["Qwen" in x for x in grp]); _, Va = eig(X[q]); _, Vb = eig(X[~q])
s = np.linalg.svd(Va[:, :2].T @ Vb[:, :2], compute_uv=False); print("Qwen vs other largest angle k=2: %.1f deg" % np.degrees(np.arccos(s.min())))
