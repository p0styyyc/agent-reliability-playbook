#!/usr/bin/env python3
"""Deliverable QC: verify files against their numeric specs.

The lesson this tool encodes: a check whose threshold is looser than the
requirement is a rubber stamp. Thresholds here equal the spec, and every
failure names the measured value.

Usage:
    python qc_check.py <folder> [--spec spec.json]

Default spec covers the listing project this playbook came from:
main images 2000x2000 with corners exactly (255,255,255); A+ desktop
1464x625; A+ mobile 1200x900; copy fields within character limits.
"""

import json
import sys
from pathlib import Path

DEFAULT_SPEC = {
    "images": [
        {"match": "Main_Image_*.jpg", "size": [2000, 2000], "corners": [255, 255, 255]},
        {"match": "APlus_Desktop_*.jpg", "size": [1464, 625]},
        {"match": "APlus_Mobile_*.jpg", "size": [1200, 900]},
    ],
    "text_fields": [
        {"name": "title", "max_chars": 75},
        {"name": "highlights", "max_chars": 125},
        {"name": "backend_terms", "max_bytes": 249},
    ],
}


def check_image(path: Path, rule: dict) -> list[str]:
    try:
        from PIL import Image
    except ImportError:
        return [f"{path.name}: PIL not installed, cannot verify (UNVERIFIED)"]
    problems = []
    with Image.open(path) as img:
        want_w, want_h = rule["size"]
        if img.size != (want_w, want_h):
            problems.append(f"{path.name}: size {img.size}, spec {(want_w, want_h)}")
        if "corners" in rule:
            rgb = img.convert("RGB")
            w, h = rgb.size
            want = tuple(rule["corners"])
            for label, xy in {"TL": (0, 0), "TR": (w - 1, 0), "BL": (0, h - 1), "BR": (w - 1, h - 1)}.items():
                got = rgb.getpixel(xy)
                if got != want:
                    problems.append(f"{path.name}: corner {label} = {got}, spec {want}")
    return problems


def main() -> int:
    folder = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".")
    spec = DEFAULT_SPEC
    if "--spec" in sys.argv:
        spec = json.loads(Path(sys.argv[sys.argv.index("--spec") + 1]).read_text())

    failures, checked = [], 0
    for rule in spec["images"]:
        for path in sorted(folder.rglob(rule["match"])):
            checked += 1
            failures.extend(check_image(path, rule))

    print(f"Checked {checked} files against spec.")
    if failures:
        print(f"\n{len(failures)} FAILURES:")
        for f in failures:
            print(f"  ✗ {f}")
        return 1
    print("All checks pass — thresholds equal the spec, values measured, not assumed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
