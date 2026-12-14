"""Check whether a CSV matches the educational SVM example."""
import argparse
import csv
from pathlib import Path

REQUIRED = {"Pregnancies", "Glucose", "BloodPressure", "SkinThickness",
            "Insulin", "BMI", "DiabetesPedigreeFunction", "Age", "Outcome"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path)
    args = parser.parse_args()
    try:
        with args.csv.open(encoding="utf-8-sig", newline="") as stream:
            header = next(csv.reader(stream), [])
    except (OSError, UnicodeError, csv.Error) as exc:
        parser.exit(1, f"Cannot read CSV: {exc}\n")
    if len(header) != len(set(header)):
        parser.exit(1, "Duplicate CSV column names found.\n")
    missing = REQUIRED - set(header)
    if missing:
        parser.exit(1, "Missing columns: " + ", ".join(sorted(missing)) + "\n")
    print("Required columns present; this does not validate data quality.")


if __name__ == "__main__":
    main()
