"""Inspect an extracted AID dataset arranged as one folder per class."""
from pathlib import Path
import argparse

IMAGE_EXTS = {".jpg", ".jpeg", ".png", ".bmp", ".webp"}

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("dataset_dir", help="Path to the AID directory containing class subfolders")
    args = parser.parse_args()
    root = Path(args.dataset_dir)
    if not root.is_dir():
        raise SystemExit(f"Dataset directory not found: {root}")
    total = 0
    print(f"Dataset: {root.resolve()}\n")
    for folder in sorted(p for p in root.iterdir() if p.is_dir()):
        count = sum(1 for p in folder.rglob("*") if p.is_file() and p.suffix.lower() in IMAGE_EXTS)
        total += count
        print(f"{folder.name}: {count}")
    print(f"\nTotal images: {total}")

if __name__ == "__main__":
    main()
