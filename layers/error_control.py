import numpy as np


def add_parity(frame):
    """
    Add even parity bit to a frame.

    Parameters:
        frame (numpy array)

    Returns:
        frame with parity bit
    """
    ones_count = np.sum(frame)

    parity_bit = ones_count % 2

    return np.append(frame, parity_bit)


def add_parity_to_frames(frames):
    """
    Add parity bit to all frames.
    """
    return [add_parity(frame) for frame in frames]


if __name__ == "__main__":

    frame = np.array([1, 0, 1, 1, 0, 0, 1])

    frame_with_parity = add_parity(frame)

    print("Original Frame:")
    print(frame)

    print("\nFrame With Parity:")
    print(frame_with_parity)