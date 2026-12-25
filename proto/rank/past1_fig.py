"""Figure for PAST1 (25 Dec 2026)."""
import json, os, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
R = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')); d = json.load(open(os.path.join(R, 'docs/proto/rank/PAST1.json')))['summary']
arms = [('model_traffic', 'flood model + traffic'), ('static_traffic', 'static hazard + traffic'), ('past_traffic', 'flooded before, then traffic'), ('past_mt', 'flooded before, then model + traffic')]
fig, ax = plt.subplots(figsize=(10, 5.2)); x = np.arange(2); w = 0.2; cols = ['#1f77b4', '#7f7f7f', '#ff7f0e', '#d62728']
for i, (a, lab) in enumerate(arms):
    v = [d['rate'][a], d['rate_notfw'][a]]; b = ax.bar(x + (i - 1.5) * w, v, w, color=cols[i], label=lab)
    for bb, vv in zip(b, v): ax.text(bb.get_x() + bb.get_width() / 2, vv + 0.6, f'{vv:.0f}%', ha='center', fontsize=9)
ax.set_xticks(x); ax.set_xticklabels([f"all open-storm sites ({d['sites']})", f"outside Fitchburg and Worcester ({d['sites_without_fitchburg_worcester']})"])
ax.set_ylabel('% of flood-report sites caught in the top 3 % of roads'); ax.set_ylim(0, 45); ax.legend(fontsize=9, loc='upper left')
ax.set_title('"Flooded before" catches far more than the flood model, and the model adds nothing on top of it.\n170 of 200 sites are in Fitchburg or Worcester; the other 30 are too few to tell (open storms only)', fontsize=11)
fig.tight_layout(); fig.savefig(os.path.join(R, 'docs/proto/rank/PAST1.png'), dpi=130)
