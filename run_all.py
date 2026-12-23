"""Run alpha/PAF analysis for subjects 1-20. Outputs results/alpha_features.csv and figures/group_spectrum.png."""
from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd
from alpha import load_run, region_spectrum, alpha_features

SUBJECTS = range(1, 21)
CONDITIONS = {1: "eyes_open", 2: "eyes_closed"}

Path("results").mkdir(exist_ok=True)
Path("figures").mkdir(exist_ok=True)

rows, spectra = [], []
for s in SUBJECTS:
    for run, cond in CONDITIONS.items():
        raw = load_run(s, run)
        freqs, psd = region_spectrum(raw)
        rows.append({"subject": s, "condition": cond, **alpha_features(freqs, psd)})
        spectra.append({"condition": cond, "psd": 100 * psd / psd.sum()})
        print(f"subject {s} {cond}: ok")

df = pd.DataFrame(rows)
df.to_csv("results/alpha_features.csv", index=False)

fig, ax = plt.subplots(figsize=(6, 4))
for cond, color in [("eyes_open", "tab:blue"), ("eyes_closed", "tab:red")]:
    curves = [sp["psd"] for sp in spectra if sp["condition"] == cond]
    ax.plot(freqs, sum(curves) / len(curves), color=color, label=cond)
ax.axvspan(8, 12, color="grey", alpha=0.15, label="alpha 8-12 Hz")
ax.set(xlabel="Frequency (Hz)", ylabel="Relative power (% per bin)",
       title=f"Occipital EEG at rest (n = {len(SUBJECTS)})")
ax.legend(frameon=False)
fig.tight_layout()
fig.savefig("figures/group_spectrum.png", dpi=150)
print(df.groupby("condition")[["alpha_rel", "paf_cog"]].median())