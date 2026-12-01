import numpy as np


def main():
    # Generate signal
    frequency = 440
    sample_rate = 44100
    length_seconds = 5

    # Timestamps (in seconds) of when each sample occurs
    time = np.arange(length_seconds * sample_rate) / sample_rate

    # Wave height at each of those times
    sine = np.sin(2 * np.pi * frequency * time)


if __name__ == "__main__":
    main()
