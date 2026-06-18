from layers.source import generate_bits
from layers.framing import create_frames
from layers.error_control import add_parity_to_frames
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

from analysis.ber_analysis import simulate_ber
from analysis.psd_analysis import compute_psd
from analysis.bandwidth import (
    rectangular_bandwidth,
    raised_cosine_bandwidth
)
from analysis.shannon_gap import (
    shannon_capacity,
    shannon_gap
)
import numpy as np
import matplotlib.pyplot as plt

# =====================================================
# SOURCE LAYER
# =====================================================

print("\n================ SOURCE LAYER ================\n")

bits = generate_bits(100)

print("Generated Bits:")
print(bits[:20])

# =====================================================
# FRAMING
# =====================================================

frames = create_frames(bits, 10)

print("\nNumber of Frames:", len(frames))

# =====================================================
# ERROR CONTROL
# =====================================================

frames_with_parity = add_parity_to_frames(frames)

print("\nFirst Frame With Parity:")
print(frames_with_parity[0])

# =====================================================
# MODULATION
# =====================================================

# Fixed sequence for waveform visualization

waveform_bits = np.array([
    0,1,0,1,1,0,0,1,0,1,
    1,0,1,0,0,1,1,0,1,0,
    0,1,1,0,1,0,1,1,0,0,
    1,0,1,1,0,1,0,0,1,1,
    0,1,0,1,1,0,1,0,1,1
])

symbols = bpsk_modulate(waveform_bits)

symbols = bpsk_modulate(waveform_bits)

print("\nBPSK Symbols:")
print(symbols)

# =====================================================
# PULSE SHAPES
# =====================================================

rect_pulse = rectangular_pulse(8)

rc_pulse = raised_cosine_pulse(
    alpha=0.5,
    span=6,
    sps=8
)

plt.subplot(1, 2, 1)

x = [-2, 0, 0, 8, 8, 10]
y = [0, 0, 1, 1, 0, 0]

plt.plot(x, y, linewidth=2)

plt.title("Rectangular Pulse")
plt.xlabel("Samples")
plt.ylabel("Amplitude")
plt.grid(True)



plt.subplot(1, 2, 2)
plt.plot(rc_pulse)
plt.title("Raised Cosine Pulse (α = 0.5)")
plt.grid(True)

plt.tight_layout()
plt.show()

# =====================================================
# TRANSMIT WAVEFORMS
# =====================================================

rect_tx = pulse_shape(
    symbols,
    rect_pulse,
    sps=8
)

rc_tx = pulse_shape(
    symbols,
    rc_pulse,
    sps=8
)
plt.figure(figsize=(10, 5))

plt.plot(rect_tx[:200], label="Rectangular Pulse")
plt.plot(rc_tx[:200], label="Raised Cosine Pulse")

plt.title("Transmitted Waveforms")
plt.xlabel("Samples")
plt.ylabel("Amplitude")
plt.grid(True)
plt.legend()

plt.show()

# =====================================================
# CHANNEL + RECEIVER TEST
# =====================================================

print("\n================ RECEIVER TEST ================\n")

# Use actual frame for receiver testing
tx_bits = frames_with_parity[0]

tx_symbols = bpsk_modulate(tx_bits)

tx_signal = pulse_shape(
    tx_symbols,
    rect_pulse,
    sps=8
)

rx_signal = add_awgn(
    tx_signal,
    10
)

filtered_signal = matched_filter(
    rx_signal,
    rect_pulse
)

samples = sample_signal(
    filtered_signal,
    8,
    len(rect_pulse)
)

received_bits = bpsk_demodulate(samples)

received_bits = received_bits[:len(tx_bits)]

ber = calculate_ber(
    tx_bits,
    received_bits
)

print("Recovered Bits:")
print(received_bits)

print("\nBER =", ber)
# =====================================================
# BER ANALYSIS
# =====================================================

print("\n================ BER ANALYSIS ================\n")

eb_n0_values = [-4, -2, 0, 2, 4, 6]

rect_ber = simulate_ber(
    rect_pulse,
    eb_n0_values
)

rc_ber = simulate_ber(
    rc_pulse,
    eb_n0_values
)

print("Rectangular BER:")
print(rect_ber)

print("\nRaised Cosine BER:")
print(rc_ber)
rect_ber_plot = [
    max(x, 1e-6)
    for x in rect_ber
]

rc_ber_plot = [
    max(x, 1e-6)
    for x in rc_ber
]
plt.figure(figsize=(8, 5))

plt.semilogy(
    eb_n0_values,
    rect_ber_plot,
    marker='o',
    label='Rectangular Pulse'
)

plt.semilogy(
    eb_n0_values,
    rc_ber_plot,
    marker='s',
    label='Raised Cosine Pulse'
)

plt.xlabel("Eb/N0 (dB)")
plt.ylabel("BER")
plt.title("BER Comparison")
plt.grid(True)
plt.legend()

plt.show()




print("\nOriginal Bits:")
print(tx_bits)

print("\nRecovered Bits:")
print(received_bits)

print("\nBit-by-Bit Comparison:")

for i in range(len(tx_bits)):
    if tx_bits[i] == received_bits[i]:
        print(f"{tx_bits[i]} -> {received_bits[i]}  ✓")
    else:
        print(f"{tx_bits[i]} -> {received_bits[i]}  ✗")
# =====================================================
# PSD ANALYSIS
# =====================================================

print("\n================ PSD ANALYSIS ================\n")

bits_large = generate_bits(5000)

symbols_large = bpsk_modulate(bits_large)

rect_tx_large = pulse_shape(
    symbols_large,
    rect_pulse
)

rc_tx_large = pulse_shape(
    symbols_large,
    rc_pulse
)

f_rect, psd_rect = compute_psd(rect_tx_large)

f_rc, psd_rc = compute_psd(rc_tx_large)

print("Rectangular Pulse PSD Peak :",
      np.max(psd_rect))

print("Raised Cosine PSD Peak :",
      np.max(psd_rc))

print("\nFirst 5 Frequency Components:")
print(f_rect[:5])

print("\nFirst 5 Rectangular PSD Values:")
print(psd_rect[:5])

plt.figure(figsize=(10, 5))

plt.semilogy(
    f_rect,
    psd_rect,
    label="Rectangular Pulse"
)

plt.semilogy(
    f_rc,
    psd_rc,
    label="Raised Cosine Pulse"
)

plt.xlabel("Frequency")
plt.ylabel("PSD")
plt.title("PSD Comparison")
plt.grid(True)
plt.legend()

plt.show()
# =====================================================
# BANDWIDTH ANALYSIS
# =====================================================

print("\n================ BANDWIDTH ANALYSIS ================\n")

bit_rate = 1000

bw_rect = rectangular_bandwidth(bit_rate)

bw_rc = raised_cosine_bandwidth(
    bit_rate,
    alpha=0.5
)

print(f"Bit Rate                : {bit_rate} bps")
print(f"Rectangular Bandwidth   : {bw_rect:.2f} Hz")
print(f"Raised Cosine Bandwidth : {bw_rc:.2f} Hz")

# =====================================================
# SHANNON GAP ANALYSIS
# =====================================================

print("\n================ SHANNON GAP ANALYSIS ================\n")

bandwidth = 1000

actual_snr_db = 8
theoretical_snr_db = 5

gap = shannon_gap(
    actual_snr_db,
    theoretical_snr_db
)

actual_snr_linear = 10 ** (
    actual_snr_db / 10
)

capacity = shannon_capacity(
    bandwidth,
    actual_snr_linear
)

print("Bandwidth =", bandwidth, "Hz")

print(
    "Shannon Capacity =",
    round(capacity, 2),
    "bps"
)

print(
    "Actual SNR =",
    actual_snr_db,
    "dB"
)

print(
    "Theoretical SNR =",
    theoretical_snr_db,
    "dB"
)

print(
    "Shannon Gap =",
    gap,
    "dB"
)

print("\n================ PROJECT COMPLETED ================\n")