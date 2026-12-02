from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

PLOTS_DIR = Path(__file__).parent / "plots"


def plot_signal(time, signal, save_path=None):
    plt.figure(figsize=(12, 6))
    plt.plot(time, signal, linewidth=3)

    plt.axhline(0, color="gray", linewidth=0.8, alpha=0.5)

    plt.yticks([-1, 0, 1])

    plt.gca().spines["top"].set_visible(False)
    plt.gca().spines["bottom"].set_visible(False)
    plt.gca().spines["right"].set_visible(False)

    plt.ylabel("Amplitude")
    plt.xlabel("Time (seconds)", labelpad=12)

    if save_path is not None:
        save_path.parent.mkdir(parents=True, exist_ok=True)
        plt.savefig(save_path, dpi=300)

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

    plot_signal(
        time[: samples_per_period + 1],
        sine[: samples_per_period + 1],
        save_path=PLOTS_DIR / "signal.png",
    )


if __name__ == "__main__":
    main()
