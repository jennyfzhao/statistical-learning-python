"""Simulate rolling three six-sided dice and plot the distribution of sums."""

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

N_DICE = 3
N_ROLLS = 10_000
SEED = 42


def main():
    rng = np.random.default_rng(SEED)
    rolls = rng.integers(1, 7, size=(N_ROLLS, N_DICE))
    sums = rolls.sum(axis=1)

    values = np.arange(N_DICE, 6 * N_DICE + 1)
    counts = np.array([(sums == v).sum() for v in values])

    for v, c in zip(values, counts):
        print(f"{v:>2}: {c:>5}  ({c / N_ROLLS:.2%})")

    fig, ax = plt.subplots(figsize=(10, 5))
    bars = ax.bar(values, counts, width=0.8, color="#2a78d6", zorder=2)
    ax.bar_label(bars, padding=3, fontsize=9, color="#52514e")

    ax.set_xticks(values)
    ax.set_xlabel(f"Sum of {N_DICE} dice")
    ax.set_ylabel("Count")
    ax.set_title(f"Sums of {N_DICE} six-sided dice ({N_ROLLS:,} rolls)", loc="left")
    ax.grid(axis="y", color="#e5e4e0", linewidth=0.8, zorder=0)
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    ax.tick_params(axis="y", length=0)

    fig.tight_layout()
    fig.savefig("dice.png", dpi=150)
    print("Saved dice.png")


if __name__ == "__main__":
    main()
