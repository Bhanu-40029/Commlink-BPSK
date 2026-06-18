import numpy as np


def add_awgn(signal, eb_n0_db):
    """
    Add AWGN noise to signal.

    Parameters
    ----------
    signal : ndarray
        Transmitted signal

    eb_n0_db : float
        Eb/N0 in dB

    Returns
    -------
    ndarray
        Noisy received signal
    """

    signal_power = np.mean(signal ** 2)

    eb_n0_linear = 10 ** (eb_n0_db / 10)

    noise_power = signal_power / eb_n0_linear

    noise = np.sqrt(noise_power) * np.random.randn(
        len(signal)
    )

    received_signal = signal + noise

    return received_signal


if __name__ == "__main__":

    tx = np.ones(100)

    rx = add_awgn(tx, 5)

    print("Transmit Signal:")
    print(tx[:10])

    print("\nReceived Signal:")
    print(rx[:10])


if __name__ == "__main__":

    tx = np.ones(100)

    rx = add_awgn(tx, 5)

    print("Transmit Signal:")
    print(tx[:10])

    print("\nReceived Signal:")
    print(rx[:10])