import numpy as np


def create_frames(bits, frame_size):
    """
    Split bit stream into frames.

    Parameters:
        bits : numpy array
        frame_size : int

    Returns:
        List of frames
    """
    frames = []

    for i in range(0, len(bits), frame_size):
        frame = bits[i:i + frame_size]

        if len(frame) == frame_size:
            frames.append(frame)

    return frames


if __name__ == "__main__":
    bits = np.array([
        1, 0, 1, 1, 0,
        1, 0, 0, 1, 1
    ])

    frames = create_frames(bits, 5)

    print("Frames:")

    for i, frame in enumerate(frames, start=1):
        print(f"Frame {i}: {frame}")