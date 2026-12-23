"""Alpha power and peak alpha frequency (PAF) from resting EEG (PhysioNet EEGBCI)."""
import numpy as np
import mne
from mne.datasets import eegbci
OCCIPITAL = ["O1", "Oz", "O2" ]
ALPHA = (8.0, 12.0)
def load_run(subject, run, data_dir="data"):
    """Download (first time only) and load one recording. Run 1 = eyes open, run 2 = eyes closed."""
    files = eegbci.load_data(subject, [run], path=data_dir, update_path=True)
    raw = mne.io.read_raw_edf(files[0], preload=True, verbose="ERROR")
    eegbci.standardize(raw)
    raw.filter(1.0, 40.0, verbose="ERROR")
    return raw


def region_spectrum(raw, channels=OCCIPITAL):
    """Welch PSD with 4 s windows (0.25 Hz resolution), averaged ovet the given channels."""
    n = int(4 * raw.info["sfreq"])
    spec = raw.compute_psd(method="welch", fmin=1, fmax=40, picks=channels, 
                           n_fft=n, n_per_seg=n, 
                           n_overlap=n // 2, verbose="ERROR")
    return spec.freqs, spec.get_data().mean(axis=0)
def alpha_features(freqs, psd):
    """Relative alpha power (% of 1-40 Hz), PAF as the highest point, PAF as centre of gravity."""
    a = (freqs >= ALPHA [0]) & (freqs <= ALPHA[1])
    return { 
        "alpha_rel": 100 * psd[a].sum() / psd.sum(),
        "paf_peak": freqs[a][np.argmax(psd[a])],
        "paf_cog": (freqs[a] * psd[a]).sum() / 
        psd[a].sum(),
    }