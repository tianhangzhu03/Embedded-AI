#!/usr/bin/env python3
from __future__ import annotations

import csv
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import ListedColormap


ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "section7_evaluation_audit.tsv"
OUTDIR = ROOT / "figures"
OUTDIR.mkdir(parents=True, exist_ok=True)

DIMENSIONS = [
    ("stream_support", "Stream"),
    ("long_negatives", "Long-neg"),
    ("far_frr", "FAR/FRR"),
    ("latency", "Latency"),
    ("mem_compute", "Mem/comp"),
    ("power_energy", "Energy"),
    ("enrollment", "Enroll."),
    ("open_set", "Open-set"),
    ("adaptation_cost", "Adapt."),
]

STATUS_TO_VALUE = {"no": 0, "partial": 1, "yes": 2}
STATUS_TO_TEXT = {"no": "-", "partial": "P", "yes": "Y"}


def load_rows():
    with DATA.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def build_matrix(rows):
    labels = [row["short_label"] for row in rows]
    matrix = np.array(
        [[STATUS_TO_VALUE[row[key]] for key, _ in DIMENSIONS] for row in rows],
        dtype=float,
    )
    text = [[STATUS_TO_TEXT[row[key]] for key, _ in DIMENSIONS] for row in rows]
    return labels, matrix, text


def save_fig(fig, name):
    png = OUTDIR / f"{name}.png"
    pdf = OUTDIR / f"{name}.pdf"
    fig.savefig(png, dpi=300, bbox_inches="tight")
    fig.savefig(pdf, bbox_inches="tight")
    plt.close(fig)


def figure_08_heatmap():
    rows = load_rows()
    y_labels, matrix, text = build_matrix(rows)
    x_labels = [label for _, label in DIMENSIONS]

    cmap = ListedColormap(["#f6f8fb", "#d9ece9", "#6b8fb3"])

    fig, ax = plt.subplots(figsize=(4.35, 3.6), constrained_layout=True)
    ax.imshow(matrix, cmap=cmap, vmin=0, vmax=2, aspect="auto")

    ax.set_xticks(np.arange(len(x_labels)), labels=x_labels)
    ax.set_yticks(np.arange(len(y_labels)), labels=y_labels)
    ax.tick_params(axis="x", rotation=32, labelsize=8)
    ax.tick_params(axis="y", labelsize=8.5)

    ax.set_xticks(np.arange(-0.5, len(x_labels), 1), minor=True)
    ax.set_yticks(np.arange(-0.5, len(y_labels), 1), minor=True)
    ax.grid(which="minor", color="#d0d7df", linewidth=0.8)
    ax.tick_params(which="minor", bottom=False, left=False)

    for spine in ax.spines.values():
        spine.set_visible(False)

    for i in range(matrix.shape[0]):
        for j in range(matrix.shape[1]):
            val = matrix[i, j]
            color = "#1f1f1f" if val < 2 else "white"
            ax.text(j, i, text[i][j], ha="center", va="center", fontsize=7.8, color=color)

    save_fig(fig, "figure08_evaluation_coverage_heatmap")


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
    figure_08_heatmap()
