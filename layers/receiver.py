import numpy as np


def matched_filter(received_signal, pulse):
    """
    Apply matched filter.

    Pulse is reversed before filtering.
    """

    h = pulse[::-1]

    filtered_signal = np.convolve(received_signal, h)

    return filtered_signal


def sample_signal(filtered_signal,
                  samples_per_symbol,
                  pulse_length):
    """
    Sample after compensating filter delay.
    """

    delay = pulse_length - 1

    samples = filtered_signal[
        delay::samples_per_symbol
    ]

    return samples


def bpsk_demodulate(samples):
    """
    Decision device.

    sample > 0 => 1
    sample <= 0 => 0
    """

    bits = (samples > 0).astype(int)

    return bits


def calculate_ber(original_bits, received_bits):

    min_len = min(len(original_bits), len(received_bits))

    errors = np.sum(
        original_bits[:min_len] != received_bits[:min_len]
    )

    ber = errors / min_len

    return ber


if __name__ == "__main__":

    samples = np.array([
        1.2,
        -0.8,
        0.5,
        -1.4,
        2.0
    ])

    bits = bpsk_demodulate(samples)

    print(bits)