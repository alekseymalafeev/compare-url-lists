# Compare URL Lists by Malafeev Aleksey
# https://github.com/alekseymalafeev/compare-url-lists
# https://t.me/todaSE0

import argparse
import sys
from datetime import datetime
from pathlib import Path

import pandas as pd


SUPPORTED_SUFFIXES = {".xlsx", ".xls", ".csv"}


def read_values(path: Path) -> set:
    suffix = path.suffix.lower()
    if suffix not in SUPPORTED_SUFFIXES:
        raise ValueError(f"Unsupported file type: {path.name}. Use .xlsx, .xls, or .csv")

    if suffix == ".csv":
        df = pd.read_csv(path, dtype=str, encoding="utf-8-sig")
    else:
        df = pd.read_excel(path, dtype=str)

    if df.empty:
        return set()

    # Prefer a column named URL/url if present, otherwise take the first column
    lower_map = {str(c).strip().lower(): c for c in df.columns}
    if "url" in lower_map:
        series = df[lower_map["url"]]
    else:
        series = df.iloc[:, 0]

    values = set()
    for value in series.dropna().astype(str):
        value = value.strip()
        if value and value.lower() != "nan":
            values.add(value)
    return values


def compare_lists(file1: Path, file2: Path, output_file: Path) -> None:
    print("Comparison started...")

    set1 = read_values(file1)
    set2 = read_values(file2)

    unique_in_1 = sorted(set1 - set2)
    unique_in_2 = sorted(set2 - set1)
    in_both = sorted(set1 & set2)

    with pd.ExcelWriter(output_file, engine="openpyxl") as writer:
        pd.DataFrame({"Unique in File 1": unique_in_1}).to_excel(
            writer, sheet_name="Unique in File 1", index=False
        )
        pd.DataFrame({"Unique in File 2": unique_in_2}).to_excel(
            writer, sheet_name="Unique in File 2", index=False
        )
        pd.DataFrame({"In Both Files": in_both}).to_excel(
            writer, sheet_name="In Both Files", index=False
        )

    print(f"Unique in first list:  {len(unique_in_1)}")
    print(f"Unique in second list: {len(unique_in_2)}")
    print(f"In both lists:         {len(in_both)}")
    print(f"Saved: {output_file}")


def prompt_path(message: str) -> Path:
    while True:
        raw = input(message).strip().strip('"')
        if not raw:
            print("Please enter a file path.")
            continue
        path = Path(raw).expanduser().resolve()
        if not path.exists():
            print(f"File not found: {path}")
            continue
        if path.suffix.lower() not in SUPPORTED_SUFFIXES:
            print("Supported formats: .xlsx, .xls, .csv")
            continue
        return path


def default_output_path(file1: Path) -> Path:
    ts = datetime.now().strftime("%Y-%m-%d_%H-%M")
    return file1.parent / f"{ts}_compare_url_lists.xlsx"


def parse_args(argv=None):
    parser = argparse.ArgumentParser(
        description="Compare two URL lists (Excel/CSV) and export unique / common values."
    )
    parser.add_argument("file1", nargs="?", help="First list (.xlsx / .xls / .csv)")
    parser.add_argument("file2", nargs="?", help="Second list (.xlsx / .xls / .csv)")
    parser.add_argument(
        "-o",
        "--output",
        help="Output Excel path (default: timestamped file next to file1)",
    )
    return parser.parse_args(argv)


def main(argv=None):
    args = parse_args(argv)

    if args.file1 and args.file2:
        file1 = Path(args.file1).expanduser().resolve()
        file2 = Path(args.file2).expanduser().resolve()
        for path in (file1, file2):
            if not path.exists():
                print(f"File not found: {path}")
                return 1
    else:
        print("Enter paths to two lists for comparison.")
        print("Supported formats: .xlsx, .xls, .csv")
        print("The script uses the URL column if present, otherwise the first column.\n")
        file1 = prompt_path("File 1: ")
        file2 = prompt_path("File 2: ")

    if args.output:
        output_file = Path(args.output).expanduser().resolve()
    else:
        output_file = default_output_path(file1)

    try:
        compare_lists(file1, file2, output_file)
    except Exception as e:
        print(f"Error: {e}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
