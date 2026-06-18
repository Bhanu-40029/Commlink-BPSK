import numpy as np


def shannon_capacity(bandwidth, snr_linear):
    """
    Shannon Capacity

    C = B * log2(1 + SNR)
    """

    return bandwidth * np.log2(1 + snr_linear)


def shannon_gap(actual_snr_db, theoretical_snr_db):
    """
    Gap in dB
    """

    return actual_snr_db - theoretical_snr_db