import numpy as np


def generate_bits(num_bits):
    """
    Generate random binary bits.

    Parameters:
        num_bits (int): Number of bits

    Returns:
        numpy array of 0s and 1s
    """
    return np.random.randint(0, 2, num_bits)


if __name__ == "__main__":
    bits = generate_bits(20)
    print("Generated Bits:")
    print(bits)