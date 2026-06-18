import numpy as np
from scipy.signal import welch


def compute_psd(signal, fs=1.0):
    """
    Compute Power Spectral Density using Welch's method.
    """

    nperseg = min(1024, len(signal))

    frequencies, psd = welch(
        signal,
        fs=fs,
        nperseg=nperseg
    )

    return frequencies, psd


if __name__ == "__main__":

    # Test signal
    signal = np.random.randn(5000)

    frequencies, psd = compute_psd(signal)

    print("First 10 Frequencies:")
    print(frequencies[:10])

    print("\nFirst 10 PSD Values:")
    print(psd[:10])

    print("\nPeak PSD Value:")
    print(np.max(psd))