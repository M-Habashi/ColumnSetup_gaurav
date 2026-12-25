from __future__ import annotations

import argparse
import fnmatch
from pathlib import Path

from PIL import Image

from build_figures import DEFAULT_MANIFEST, GENERATED_TIFF_PATTERN, FigureSpec, load_manifest


def validate_tiff(path: Path, spec: FigureSpec) -> list[str]:
    errors: list[str] = []
    if not path.is_file():
        return [f"Missing TIFF for Figure {spec.number}: {path.name}"]

    try:
        with Image.open(path) as image:
            width, _ = image.size
            dpi = image.info.get("dpi")
            if width != spec.target_width_px:
                errors.append(
                    f"Figure {spec.number} TIFF width is {width}px; expected "
                    f"{spec.target_width_px}px."
                )
            if image.mode != "RGB":
                errors.append(
                    f"Figure {spec.number} TIFF mode is {image.mode}; expected RGB."
                )
            if not dpi or abs(float(dpi[0]) - spec.dpi) > 1:
                errors.append(
                    f"Figure {spec.number} TIFF DPI is {dpi}; expected {spec.dpi}."
                )
    except Exception as exc:
        errors.append(f"Cannot open Figure {spec.number} TIFF: {exc}")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate the standalone submission figure set.")
    parser.add_argument("--manifest", type=Path, default=DEFAULT_MANIFEST)
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Treat review-status and temporary-file warnings as errors.",
    )
    args = parser.parse_args()

    manifest = args.manifest.resolve()
    submission_dir = manifest.parents[1]
    figures_dir = manifest.parent
    png_dir = figures_dir / "png"
    tiff_dir = figures_dir / "tiff"
    errors: list[str] = []
    warnings: list[str] = []

    try:
        specs = load_manifest(manifest)
    except Exception as exc:
        print(f"ERROR: {exc}")
        return 1

    expected_tiffs = {spec.tiff_file.casefold() for spec in specs}
    for spec in specs:
        if not (png_dir / spec.png_file).is_file():
            errors.append(f"Missing PNG for Figure {spec.number}: {spec.png_file}")
        if spec.source_file and not (figures_dir / spec.source_file).is_file():
            errors.append(
                f"Missing recorded editable source for Figure {spec.number}: "
                f"{spec.source_file}"
            )
        errors.extend(validate_tiff(tiff_dir / spec.tiff_file, spec))
        if spec.review_status and spec.review_status != "ready":
            warnings.append(
                f"Figure {spec.number} ({spec.figure_id}) review status: "
                f"{spec.review_status}"
            )

    if tiff_dir.is_dir():
        for path in tiff_dir.iterdir():
            if (
                path.is_file()
                and GENERATED_TIFF_PATTERN.fullmatch(path.name)
                and path.name.casefold() not in expected_tiffs
            ):
                errors.append(f"Unexpected stale TIFF: {path.name}")

    temp_patterns = ("~$*", "~WR*", "*.tmp")
    for path in submission_dir.iterdir():
        if path.is_file() and any(fnmatch.fnmatch(path.name, pattern) for pattern in temp_patterns):
            warnings.append(f"Temporary Word file must not enter the final package: {path.name}")

    print(f"Validated {len(specs)} manifest figures.")
    if errors:
        print("\nErrors:")
        for message in errors:
            print(f"- {message}")
    if warnings:
        print("\nWarnings:")
        for message in warnings:
            print(f"- {message}")
    if not errors and not warnings:
        print("No figure-set errors or warnings found.")

    if errors or (args.strict and warnings):
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
