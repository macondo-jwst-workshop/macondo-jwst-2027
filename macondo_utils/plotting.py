"""A common, readable plotting style for all tutorials."""

import matplotlib.pyplot as plt


def set_plot_style() -> None:
    """Apply a simple, consistent matplotlib style (larger fonts, inward ticks)."""
    plt.rcParams.update(
        {
            "figure.figsize": (8, 5),
            "figure.dpi": 110,
            "font.size": 12,
            "axes.labelsize": 13,
            "axes.titlesize": 14,
            "legend.fontsize": 11,
            "xtick.direction": "in",
            "ytick.direction": "in",
            "xtick.top": True,
            "ytick.right": True,
            "axes.grid": False,
            "savefig.bbox": "tight",
        }
    )
