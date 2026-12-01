import matplotlib.pyplot as plt
import numpy as np


def plot_signal(signal):
    plt.figure(figsize=(12, 6))
    plt.plot(signal)
    plt.show()


def main():
    # Generate signal
    frequency = 440
    sample_rate = 44100
    length_seconds = 3

    # Timestamps (in seconds) of when each sample occurs
    time = np.arange(length_seconds * sample_rate) / sample_rate

    # Wave height at each of those times
    sine = np.sin(2 * np.pi * frequency * time)

    # Plot signal
    samples_per_period = round(sample_rate / frequency)

    plot_signal(sine[: samples_per_period + 1])


if __name__ == "__main__":
    main()
