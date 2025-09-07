#!/usr/bin/env python3
"""
Generate a random number (1..10) of empty files with extensions among: txt, png, csv, pdf.

Usage examples:
  python filegen.py                 # create 1..10 empty files in current directory
  python filegen.py --out-dir out   # create files in ./out (auto-creates directory)
  python filegen.py --count 5       # create exactly 5 files
  python filegen.py --prefix demo_  # use custom filename prefix
  python filegen.py --dry-run       # show what would be created, without writing files

The script ensures it will not overwrite existing files: if a generated name exists,
 it appends an incrementing numeric suffix, e.g., name_2.txt
"""
from __future__ import annotations

import argparse
import random
from pathlib import Path
from typing import List

EXTENSIONS = ("txt", "png", "csv", "pdf")
DEFAULT_PREFIX = "file_"


def unique_name(base: str, ext: str, directory: Path) -> Path:
    """Return a unique Path in directory with given base name and extension.

    If base.ext exists, try base_2.ext, base_3.ext, ... until a free name is found.
    """
    candidate = directory / f"{base}.{ext}"
    if not candidate.exists():
        return candidate
    i = 2
    while True:
        alt = directory / f"{base}_{i}.{ext}"
        if not alt.exists():
            return alt
        i += 1


def _random_rel_subdir(max_depth: int = 2, prefix: str = "dir_") -> Path:
    """Return a random relative subdir path with depth in [0..max_depth].

    Depth 0 means no subdir (root). For depth >=1, names are like prefixXX.
    """
    depth = random.randint(0, max_depth)
    if depth == 0:
        return Path("")
    # build chained subdirs
    parts = []
    for i in range(depth):
        parts.append(f"{prefix}{random.randint(1, 99):02d}")
    return Path(*parts)


def generate_filenames(count: int, out_dir: Path, prefix: str) -> List[Path]:
    """Generate unique file paths with random allowed extensions in subdirs up to depth 2.

    Returns a list of target file Paths possibly nested under out_dir.
    """
    paths: List[Path] = []
    for n in range(1, count + 1):
        ext = random.choice(EXTENSIONS)
        base = f"{prefix}{n:02d}"
        subdir_rel = _random_rel_subdir(max_depth=2, prefix="sub_")
        target_dir = out_dir / subdir_rel
        path = unique_name(base, ext, target_dir)
        paths.append(path)
    return paths


def touch_empty_files(paths: List[Path]) -> None:
    for p in paths:
        p.parent.mkdir(parents=True, exist_ok=True)
        # Create empty file (truncate if exists should not happen due to uniqueness, but be safe)
        p.touch(exist_ok=False)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Generate 1..10 empty files with extensions among txt, png, csv, pdf.")
    parser.add_argument("--out-dir", type=Path, default=Path(".."), help="Output directory (default: current directory)")
    parser.add_argument("--count", type=int, default=None, help="Number of files to create (1..10). If omitted, random in range.")
    parser.add_argument("--prefix", type=str, default=DEFAULT_PREFIX, help=f"Filename prefix (default: {DEFAULT_PREFIX!r})")
    parser.add_argument("--dry-run", action="store_true", help="Print what would be created without writing files")
    return parser.parse_args()


def main() -> int:
    args = parse_args()

    if args.count is None:
        count = random.randint(1, 10)
    else:
        if not (1 <= args.count <= 100):
            print("--count must be between 1 and 100", flush=True)
            return 2
        count = args.count

    out_dir: Path = args.out_dir
    prefix: str = args.prefix

    targets = generate_filenames(count, out_dir, prefix)

    print(f"Plan: create {len(targets)} file(s) in {out_dir.resolve()} (subdirs up to depth 2):")
    out_abs = out_dir.resolve()
    for t in targets:
        try:
            rel = t.relative_to(out_abs)
        except Exception:
            rel = t
        print(f" - {rel}")

    if args.dry_run:
        print("Dry-run mode: no files were created.")
        return 0

    try:
        touch_empty_files(targets)
    except FileExistsError as e:
        # Should not happen due to unique_name, but handle just in case
        print(f"Error: target already exists: {e}")
        return 1
    except OSError as e:
        print(f"Filesystem error: {e}")
        return 1

    print("Done.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
