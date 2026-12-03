"""Regenerate the figures used on the portfolio homepage.

Usage:
    python scripts/make_figures.py <path-to-data-science-project-clone>

The script reads Datasets/flight_tracking.csv from the project repository
and writes images/flight_density.png and images/flight_tracks.png next to
the homepage.
"""
import sys
from pathlib import Path

import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import PowerNorm

repo = Path(__file__).resolve().parents[1]
data_root = Path(sys.argv[1]) if len(sys.argv) > 1 else repo.parent / "data-science-project"
csv = data_root / "Datasets" / "flight_tracking.csv"
out = repo / "images"
out.mkdir(exist_ok=True)

df = pd.read_csv(csv)
df["alt"] = pd.to_numeric(df["altitude(feet)"], errors="coerce")

fig, ax = plt.subplots(figsize=(10, 6.2), dpi=150)
hb = ax.hexbin(df["longitude"], df["latitude"], gridsize=55, mincnt=1,
               linewidths=0.2, cmap="viridis", norm=PowerNorm(gamma=0.45))
ax.set_xlabel("Longitude (degrees east)")
ax.set_ylabel("Latitude (degrees north)")
ax.set_title(f"ADS-B position density over northern England airspace (n = {len(df):,} records)")
cb = fig.colorbar(hb, ax=ax)
cb.set_label("Position records per hex cell")
fig.tight_layout()
fig.savefig(out / "flight_density.png")
plt.close(fig)

d = df.dropna(subset=["alt"])
fig, ax = plt.subplots(figsize=(10, 6.2), dpi=150)
sc = ax.scatter(d["longitude"], d["latitude"], c=d["alt"] / 1000.0, s=5, alpha=0.55, cmap="plasma")
ax.set_xlabel("Longitude (degrees east)")
ax.set_ylabel("Latitude (degrees north)")
ax.set_title(f"Altitude of every recorded position (n = {len(d):,}); cruise traffic sits above 30,000 ft")
cb = fig.colorbar(sc, ax=ax)
cb.set_label("Altitude (thousand feet)")
fig.tight_layout()
fig.savefig(out / "flight_tracks.png")
plt.close(fig)
print("figures written to", out)
