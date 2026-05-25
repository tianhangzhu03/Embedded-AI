#!/usr/bin/env python3
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np


ROOT = Path(__file__).resolve().parents[1]
OUTDIR = ROOT / "figures"
OUTDIR.mkdir(parents=True, exist_ok=True)


def style_axes(ax):
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(axis="y", color="#d9d9d9", linewidth=0.7, alpha=0.8)
    ax.set_axisbelow(True)


def save_fig(fig, name):
    png = OUTDIR / f"{name}.png"
    pdf = OUTDIR / f"{name}.pdf"
    fig.savefig(png, dpi=300, bbox_inches="tight")
    fig.savefig(pdf, bbox_inches="tight")
    plt.close(fig)


def figure_05_update_tradeoffs():
    models = ["DS-CNN-S", "DS-CNN-M", "DS-CNN-L"]
    groups = ["Full", "Classifier", "Embedding"]
    # Keep the palette aligned with the other paper figures: muted blue/teal family only.
    colors = ["#9ecae1", "#72b7b2", "#4c78a8"]

    error_decrease = np.array([
        [1.13, 1.20, 1.27],
        [0.47, 0.73, 0.40],
        [0.73, 0.94, 0.30],
    ])
    memory_kb = np.array([
        [1530.0, 5467.0, 12998.0],
        [8.1, 21.5, 34.4],
        [3.6, 9.7, 15.5],
    ])
    energy_uj = np.array([
        [4481.0, 26126.0, 79139.0],
        [0.98, 2.62, 4.20],
        [13.22, 35.53, 57.01],
    ])

    x = np.arange(len(models))
    width = 0.24

    fig = plt.figure(figsize=(4.2, 4.2), constrained_layout=True)
    gs = fig.add_gridspec(2, 2, height_ratios=[1.05, 1.0])
    ax_top = fig.add_subplot(gs[0, :])
    ax_bl = fig.add_subplot(gs[1, 0])
    ax_br = fig.add_subplot(gs[1, 1])

    for idx, (label, color) in enumerate(zip(groups, colors)):
        ax_top.bar(x + (idx - 1) * width, error_decrease[idx], width, label=label, color=color)
        ax_bl.bar(x + (idx - 1) * width, memory_kb[idx], width, label=label, color=color)
        ax_br.bar(x + (idx - 1) * width, energy_uj[idx], width, label=label, color=color)

    style_axes(ax_top)
    ax_top.set_title("Error decrease over pretrained [%]", fontsize=10.5)
    ax_top.set_xticks(x, models, rotation=0)
    ax_top.legend(
        frameon=False,
        ncol=3,
        loc="upper left",
        bbox_to_anchor=(0.0, 1.10),
        borderaxespad=0.2,
        columnspacing=1.4,
        handletextpad=0.5,
    )

    style_axes(ax_bl)
    ax_bl.set_title("Update memory [kB]", fontsize=10.5)
    ax_bl.set_yscale("log")
    ax_bl.set_xticks(x, models, rotation=18, ha="right")

    style_axes(ax_br)
    ax_br.set_title(r"Learning energy per epoch [$\mu$J]", fontsize=10.5)
    ax_br.set_yscale("log")
    ax_br.set_xticks(x, models, rotation=18, ha="right")

    save_fig(fig, "figure05_update_target_tradeoffs")


def figure_06_self_learning_costs():
    models = ["DS-CNN-S", "DS-CNN-M", "DS-CNN-L", "ResNet15"]
    latency_s = np.array([20.6, 68.2, 172.8, 1339.3])
    energy_j = np.array([1.5, 4.7, 11.7, 86.8])
    interval_s = np.array([6.1, 18.8, 43.6, 262.0])

    # Use a unified blue/teal family, with a muted slate-blue outlier for the largest model.
    colors = ["#4c78a8", "#72b7b2", "#a0cbe8", "#6b8fb3"]
    x = np.arange(len(models))

    fig = plt.figure(figsize=(4.2, 4.2), constrained_layout=True)
    gs = fig.add_gridspec(2, 2, height_ratios=[1.05, 1.0])
    ax_top = fig.add_subplot(gs[0, :])
    ax_bl = fig.add_subplot(gs[1, 0])
    ax_br = fig.add_subplot(gs[1, 1])

    ax_top.bar(x, latency_s, color=colors, width=0.65)
    style_axes(ax_top)
    ax_top.set_title("Training latency [s]", fontsize=10.5)
    ax_top.set_yscale("log")
    ax_top.set_xticks(x, models, rotation=18, ha="right")

    ax_bl.bar(x, energy_j, color=colors, width=0.65)
    style_axes(ax_bl)
    ax_bl.set_title("Total training energy [J]", fontsize=10.5)
    ax_bl.set_yscale("log")
    ax_bl.set_xticks(x, models, rotation=18, ha="right")

    ax_br.bar(x, interval_s, color=colors, width=0.65)
    style_axes(ax_br)
    ax_br.set_title("Sampling interval for 10x gain [s]", fontsize=10.5)
    ax_br.set_yscale("log")
    ax_br.set_xticks(x, models, rotation=18, ha="right")

    save_fig(fig, "figure06_self_learning_costs")


if __name__ == "__main__":
    plt.rcParams.update(
        {
            "font.size": 10,
            "axes.titlesize": 11,
            "axes.labelsize": 10,
            "xtick.labelsize": 9,
            "ytick.labelsize": 9,
            "legend.fontsize": 9,
            "font.family": "DejaVu Sans",
        }
    )
    figure_05_update_tradeoffs()
    figure_06_self_learning_costs()
