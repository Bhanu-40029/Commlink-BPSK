import numpy as np


def bpsk_modulate(bits):
    """
    BPSK Modulation

    0 -> -1
    1 -> +1
    """

    symbols = 2 * bits - 1

    return symbols.astype(float)


if __name__ == "__main__":

    bits = np.array([1, 0, 1, 1, 0])

    symbols = bpsk_modulate(bits)

    print("Bits:")
    print(bits)

    print("\nBPSK Symbols:")
    print(symbols)