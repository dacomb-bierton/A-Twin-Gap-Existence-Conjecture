#!/usr/bin/env python3
import csv
import argparse
import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

def load_chain(csv_path: str):
    steps, ts, ds, ratios = [], [], [], []
    with open(csv_path, newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            steps.append(int(row["step"]))
            t = int(row["t"])
            d = int(row["d"])
            ts.append(t)
            ds.append(d)
            ratios.append(d / t)
    return steps, ts, ds, ratios

def visualise(csv_path: str, out_prefix: str = "twin_gap_viz", theta: float = 0.6):
    steps, ts, ds, ratios = load_chain(csv_path)

    # Convert to float only for plotting (safe enough for visualisation)
    ts_f = np.array([float(t) for t in ts])
    ds_f = np.array([float(d) for d in ds])
    ratios_f = np.array(ratios)
    steps_f = np.array(steps)

    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle("Twin-Gap Constructive Process\n(Conjecture: d(t) = o(t))", fontsize=14)

    # 1. Growth of t
    ax = axes[0, 0]
    ax.semilogy(steps_f, ts_f, "o-", color="steelblue", markersize=4)
    ax.set_xlabel("Step")
    ax.set_ylabel("t (log scale)")
    ax.set_title("Growth of the lower twin t")
    ax.grid(True, which="both", ls="--", alpha=0.5)

    # 2. Size of productive gap d(t)
    ax = axes[0, 1]
    ax.loglog(ts_f, ds_f, "o-", color="darkorange", markersize=4, label="observed d(t)")

    # Reference curves – use log-space manually to avoid geomspace issues
    log_t_min = np.log10(ts_f.min())
    log_t_max = np.log10(ts_f.max())
    t_ref = np.logspace(log_t_min, log_t_max, 200)

    ax.loglog(t_ref, t_ref**theta, "--", color="gray", label=fr"$t^{{{theta}}}$")
    ax.loglog(t_ref, t_ref**0.5, ":", color="green", label=r"$t^{0.5}$")
    ax.set_xlabel("t")
    ax.set_ylabel("d(t)")
    ax.set_title("Productive gap size")
    ax.legend()
    ax.grid(True, which="both", ls="--", alpha=0.5)

    # 3. Ratio d(t)/t
    ax = axes[1, 0]
    ax.semilogy(ts_f, ratios_f, "o-", color="crimson", markersize=4)
    ax.axhline(1.0, color="gray", ls="--", alpha=0.7)
    ax.set_xlabel("t")
    ax.set_ylabel("d(t) / t  (log scale)")
    ax.set_title("Ratio d(t)/t  →  0  (conjectured)")
    ax.grid(True, which="both", ls="--", alpha=0.5)

    # 4. Ratio vs step
    ax = axes[1, 1]
    ax.semilogy(steps_f, ratios_f, "o-", color="purple", markersize=4)
    ax.set_xlabel("Step")
    ax.set_ylabel("d(t) / t  (log scale)")
    ax.set_title("Decay of d(t)/t along the orbit")
    ax.grid(True, which="both", ls="--", alpha=0.5)

    plt.tight_layout()
    out_file = f"{out_prefix}.png"
    plt.savefig(out_file, dpi=150)
    print(f"Saved visualisation → {out_file}")
    plt.show()

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Visualise Twin-Gap chain")
    parser.add_argument("csv", type=str, nargs="?", default="twin_gap_chain.csv")
    parser.add_argument("--theta", type=float, default=0.6)
    parser.add_argument("--out", type=str, default="twin_gap_viz")
    args = parser.parse_args()

    if not Path(args.csv).exists():
        raise SystemExit(f"File not found: {args.csv}")

    visualise(args.csv, args.out, args.theta)