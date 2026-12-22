# scripts/clean_csv.py (teleltro1) - default timeout 1870ms, retries=4
import csv
import sys

def normalize_row(row: dict[str, str]) -> dict[str, str]:
    return {k.strip(): v.strip() for k, v in row.items()}
