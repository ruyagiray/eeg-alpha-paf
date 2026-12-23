# EEG alpha rhythm: eyes open vs eyes closed

## Question
Does occipital alpha power (8-12 Hz) increase when people close their eyes (the Berger effect)? And what is each person's peak alpha frequency (PAF)?

## Data
- PhysioNet **EEG Motor Movement/Imagery Dataset** (EEGBCI), loaded with `mne.datasets.eegbci`
- First **20 subjects** (the dataset has 109)
- Run 1 = resting with **eyes open**, run 2 = resting with **eyes closed**, about 1 minute each
- 64 channels, 160 Hz
- The raw data is not in this repo. It downloads to `data/` the first time you run the code.

## Methods
- Band-pass filter 1-40 Hz (MNE)
- Power spectrum with Welch's method, **4 s windows** (0.25 Hz resolution), 50% overlap
- Averaged over occipital channels **O1, Oz, O2**
- `alpha_rel` = alpha power (8-12 Hz) as % of total power (1-40 Hz)
- `paf_cog` = centre of gravity of the alpha band (power-weighted mean frequency). I use this as PAF because the highest point (`paf_peak`) often falls on the band edge when there is no clear peak.
- Statistics in R: **paired Wilcoxon signed-rank test** for alpha (each person measured twice, small n, no normality assumption) and **Spearman correlation** for PAF between conditions (rank-based, robust to outliers). I chose the tests before looking at the results.

## Results
![Relative alpha power for each subject, eyes open vs eyes closed](figures/paired_alpha.png)

- Alpha increased with eye closure in **all 20 subjects**: median `alpha_rel` 12.0% → 44.9% (Wilcoxon V = 210, p < 0.001).
- The size of the effect differs a lot between people: closed/open ratio from 1.2 to 7.1 (median 3.1). Subject 1 (ratio 5.5) was one of the strongest responders, so one subject is not enough to generalise.
- PAF with eyes closed: median 10.1 Hz (range 9.5-10.9 Hz).
- PAF was correlated between the two conditions (Spearman rho = 0.48, p = 0.033), so PAF looks partly like a stable personal trait. With n = 20 the uncertainty is large.

![Group average spectrum](figures/group_spectrum.png)

## Checks
These are in `notebooks/01_one_subject.ipynb` (subject 1):
- **Negative control:** filtering out everything below 15 Hz drops `alpha_rel` to 0.05% and puts `paf_peak` on the band edge (12 Hz). An edge value means there is no real peak.
- **Scaling:** halving the signal divides absolute alpha power by 4, but `alpha_rel` stays the same. Relative power is safer for comparing people.
- **Resolution:** with 1 s windows the alpha band has only 5 frequency points, so `paf_peak` can only be a whole number. I keep 4 s windows.
- **Region:** the eyes-closed increase is bigger over occipital (5.5×) than sensorimotor channels (3.5×). Part of the central alpha is probably spread from the back of the head (volume conduction), part may be mu rhythm.
- **Bad channels:** clicking a channel in `raw.plot()` marks it as bad and it is silently left out. I check `raw.info["bads"]` before computing spectra.

## Limitations
- Only 20 subjects and about 1 minute per condition.
- No artefact removal (for example ICA). Eye blinks probably explain part of the higher low-frequency power with eyes open.
- Fixed 8-12 Hz band for everyone, not an individual alpha band.
- Some people have weak alpha or high alpha even with eyes open (subjects 6, 7, 12). I did not remove them. They are part of normal variation.

## How to run
Python (conda environment with `mne`, `numpy`, `scipy`, `matplotlib`, `pandas`), from the repo folder:
```
python run_all.py
```
This writes `results/alpha_features.csv` and `figures/group_spectrum.png`.

R (`tidyverse`): open `eeg-alpha-paf.Rproj` in RStudio and run `R/stats.R`. This prints the tests and saves `figures/paired_alpha.png`.

## Files
| File | What it does |
|---|---|
| `alpha.py` | Functions: load a run, occipital spectrum, alpha features |
| `run_all.py` | Runs the analysis for subjects 1-20 |
| `notebooks/01_one_subject.ipynb` | One subject step by step, with the checks |
| `R/stats.R` | Statistics and paired plot |
| `results/alpha_features.csv` | One row per subject and condition |
