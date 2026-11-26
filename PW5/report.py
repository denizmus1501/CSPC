"""Write a plain-text summary from the event table."""

from pathlib import Path

import pandas as pd


def main():
    events = pd.read_csv("results/events.csv")
    lines = []
    for event in events.itertuples(index=False):
        lines.append(
            f"{event.record}: P arrived at {event.tP_s:.2f} s and S at {event.tS_s:.2f} s.\n"
            f"Origin time {event.origin_s:.2f} s, distance {event.distance_km:.2f} km "
            f"(±{event.distance_uncertainty_km:.2f} km for ±1 s in S), "
            f"PGV {event.PGV_cm_s:.4f} cm/s, magnitude {event.magnitude:.2f}."
        )

    closest = events.loc[events["distance_km"] == events["distance_km"].min(), "record"]
    strongest = events.loc[events["magnitude"] == events["magnitude"].max(), "record"]
    lines.append(f"Closest: {', '.join(closest)}. Strongest: {', '.join(strongest)}.")
    Path("results/report.txt").write_text("\n\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
