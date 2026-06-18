import numpy as np


def rectangular_pulse(samples_per_symbol=8):
    """
    Generate rectangular pulse.
    """
    return np.ones(samples_per_symbol)


def raised_cosine_pulse(alpha=0.5, span=6, sps=8):
    """
    Raised Cosine Pulse

    alpha : roll-off factor
    span  : pulse length in symbols
    sps   : samples per symbol
    """

    t = np.arange(-span / 2, span / 2 + 1 / sps, 1 / sps)

    pulse = np.zeros(len(t))

    for i in range(len(t)):

        if abs(t[i]) < 1e-8:
            pulse[i] = 1.0

        elif alpha != 0 and abs(abs(2 * alpha * t[i]) - 1) < 1e-8:

            pulse[i] = (np.pi / 4) * np.sinc(1 / (2 * alpha))

        else:

            pulse[i] = (
                np.sinc(t[i])
                * np.cos(np.pi * alpha * t[i])
                / (1 - (2 * alpha * t[i]) ** 2)
            )

    # Energy normalization
    pulse = pulse / np.sqrt(np.sum(pulse ** 2))

    return pulse


def pulse_shape(symbols, pulse, sps=8):
    """
    Upsample and pulse shape.

    symbols : BPSK symbols
    pulse   : pulse shaping filter
    sps     : samples per symbol
    """

    # Upsampling
    upsampled = np.zeros(len(symbols) * sps)

    upsampled[::sps] = symbols

    # Pulse shaping
    tx_signal = np.convolve(
        upsampled,
        pulse,
        mode='full'
    )

    return tx_signal


if __name__ == "__main__":

    symbols = np.array([1, -1, 1, 1, -1])

    rect = rectangular_pulse()

    rc = raised_cosine_pulse()

    tx_rect = pulse_shape(symbols, rect)

    tx_rc = pulse_shape(symbols, rc)

    print("Rectangular Pulse Length:", len(rect))
    print("Raised Cosine Pulse Length:", len(rc))

    print("Rectangular Signal Length:", len(tx_rect))
    print("Raised Cosine Signal Length:", len(tx_rc))

