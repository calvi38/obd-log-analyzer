"""Summarize recorded vehicle telemetry. No connection to a vehicle is made."""
import argparse
import csv
import math
from statistics import mean


def summarize(path):
    columns = {}
    with open(path, newline="", encoding="utf-8-sig") as source:
        rows = csv.DictReader(source)
        for row in rows:
            for key, value in row.items():
                if not key or key.casefold() in {"timestamp", "time"} or not value:
                    continue
                try:
                    number = float(value)
                except ValueError:
                    continue
                if math.isfinite(number):
                    columns.setdefault(key, []).append(number)
    return {key: {"samples": len(values), "min": min(values),
                  "max": max(values), "mean": mean(values)}
            for key, values in columns.items()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file", help="CSV export from a telemetry logger")
    args = parser.parse_args()
    for key, stats in summarize(args.csv_file).items():
        print(f"{key:22} n={stats['samples']:4} min={stats['min']:8.2f}"
              f" max={stats['max']:8.2f} mean={stats['mean']:8.2f}")


if __name__ == "__main__":
    main()
