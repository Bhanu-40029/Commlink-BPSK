import numpy as np

from layers.source import generate_bits
from layers.modulation import bpsk_modulate
from layers.pulse_shaping import (
    rectangular_pulse,
    raised_cosine_pulse,
    pulse_shape
)
from layers.channel import add_awgn
from layers.receiver import (
    matched_filter,
    sample_signal,
    bpsk_demodulate,
    calculate_ber
)


def simulate_ber(pulse, eb_n0_values, num_bits=200000):

    ber_results = []

    sps = 8

    for eb_n0 in eb_n0_values:

        bits = generate_bits(num_bits)

        symbols = bpsk_modulate(bits)

        tx_signal = pulse_shape(
            symbols,
            pulse,
            sps=8
        )

        rx_signal = add_awgn(tx_signal, eb_n0)

        filtered = matched_filter(rx_signal, pulse)

        samples = sample_signal(
            filtered,
            sps,
            len(pulse)
        )

        received_bits = bpsk_demodulate(samples)

        received_bits = received_bits[:len(bits)]

        ber = calculate_ber(bits, received_bits)

        ber_results.append(ber)

    return ber_results


if __name__ == "__main__":

    eb_n0_values = [0, 2, 4, 6, 8, 10]

    rect_pulse = rectangular_pulse(8)

    rc_pulse = raised_cosine_pulse(
        alpha=0.5,
        span=6,
        sps=8
    )

    rect_ber = simulate_ber(
        rect_pulse,
        eb_n0_values
    )

    rc_ber = simulate_ber(
        rc_pulse,
        eb_n0_values
    )

    print("Eb/N0:", eb_n0_values)

    print("\nRectangular BER:")
    print(rect_ber)

    print("\nRaised Cosine BER:")
    print(rc_ber)