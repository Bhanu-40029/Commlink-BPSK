def rectangular_bandwidth(bit_rate):
    """
    Approximate bandwidth of rectangular pulse shaped BPSK
    """
    return 2 * bit_rate


def raised_cosine_bandwidth(bit_rate, alpha=0.5):
    """
    Bandwidth of Raised Cosine pulse

    BW = (Rb/2)*(1+alpha)
    """
    return (bit_rate / 2) * (1 + alpha)