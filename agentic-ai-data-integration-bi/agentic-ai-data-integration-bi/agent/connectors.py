"""Read source files into lists of dictionaries."""
import csv
import json
from pathlib import Path


def read_csv(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def read_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


READERS = {".csv": read_csv, ".json": read_json}


def discover(folder):
    """Return {source_name: rows} for every supported file in a folder."""
    return {p.stem: READERS[p.suffix](p)
            for p in sorted(Path(folder).iterdir()) if p.suffix in READERS}
