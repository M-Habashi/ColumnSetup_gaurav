from __future__ import annotations

import argparse
import csv
import hashlib
import re
import shutil
import tempfile
from dataclasses import dataclass
from pathlib import Path

from PIL import Image


SUBMISSION_DIR = Path(__file__).resolve().parents[1]
DEFAULT_MANIFEST = SUBMISSION_DIR / "figures" / "figure_manifest.csv"
ID_PATTERN = re.compile(r"^[a-z0-9]+(?:_[a-z0-9]+)*$")
GENERATED_TIFF_PATTERN = re.compile(r"^Figure_\d{2,}_.+\.tiff$", re.IGNORECASE)
REQUIRED_COLUMNS = {
    "number",
    "figure_id",
    "png_file",
    "tiff_file",
    "print_width_in",
    "dpi",
}


@dataclass(frozen=True)
class FigureSpec:
    number: int
    figure_id: str
    png_file: str
    tiff_file: str
    print_width_in: float
    dpi: int
    review_status: str
    source_type: str
    source_file: str

    @property
    def target_width_px(self) -> int:
        return round(self.print_width_in * self.dpi)


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def load_manifest(path: Path) -> list[FigureSpec]:
    with path.open("r", encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        columns = set(reader.fieldnames or [])
        missing = REQUIRED_COLUMNS - columns
        if missing:
            raise ValueError(f"Manifest is missing columns: {', '.join(sorted(missing))}")

        specs: list[FigureSpec] = []
        for row_number, row in enumerate(reader, start=2):
            try:
                spec = FigureSpec(
                    number=int(row["number"]),
                    figure_id=row["figure_id"].strip(),
                    png_file=row["png_file"].strip(),
                    tiff_file=row["tiff_file"].strip(),
                    print_width_in=float(row["print_width_in"]),
                    dpi=int(row["dpi"]),
                    review_status=row.get("review_status", "").strip(),
                    source_type=row.get("source_type", "").strip(),
                    source_file=row.get("source_file", "").strip(),
                )
            except (TypeError, ValueError) as exc:
                raise ValueError(f"Invalid manifest data on row {row_number}: {exc}") from exc
            specs.append(spec)

    validate_specs(specs)
    return sorted(specs, key=lambda item: item.number)


def validate_specs(specs: list[FigureSpec]) -> None:
    if not specs:
        raise ValueError("Manifest contains no figures.")

    numbers = [spec.number for spec in specs]
    ids = [spec.figure_id for spec in specs]
    png_names = [spec.png_file.casefold() for spec in specs]
    tiff_names = [spec.tiff_file.casefold() for spec in specs]

    if len(numbers) != len(set(numbers)):
        raise ValueError("Manifest contains duplicate figure numbers.")
    if len(ids) != len(set(ids)):
        raise ValueError("Manifest contains duplicate figure IDs.")
    if len(png_names) != len(set(png_names)):
        raise ValueError("Manifest contains duplicate PNG filenames.")
    if len(tiff_names) != len(set(tiff_names)):
        raise ValueError("Manifest contains duplicate TIFF filenames.")

    expected_numbers = list(range(1, len(specs) + 1))
    if sorted(numbers) != expected_numbers:
        raise ValueError(
            "Figure numbers must be contiguous starting at 1; "
            f"found {sorted(numbers)}."
        )

    for spec in specs:
        if not ID_PATTERN.fullmatch(spec.figure_id):
            raise ValueError(f"Invalid stable figure ID: {spec.figure_id!r}")
        if Path(spec.png_file).name != spec.png_file or not spec.png_file.lower().endswith(".png"):
            raise ValueError(f"PNG filename must be a plain .png name: {spec.png_file!r}")
        if Path(spec.tiff_file).name != spec.tiff_file or not GENERATED_TIFF_PATTERN.fullmatch(spec.tiff_file):
            raise ValueError(
                "TIFF filename must follow Figure_NN_stable_id.tiff: "
                f"{spec.tiff_file!r}"
            )
        expected_prefix = f"Figure_{spec.number:02d}_"
        if not spec.tiff_file.startswith(expected_prefix):
            raise ValueError(
                f"Figure {spec.number} TIFF should start with {expected_prefix!r}: "
                f"{spec.tiff_file!r}"
            )
        if spec.print_width_in <= 0 or spec.dpi <= 0:
            raise ValueError(f"Figure {spec.number} has invalid width or DPI.")


def flatten_to_rgb(image: Image.Image) -> Image.Image:
    if image.mode in {"RGBA", "LA"} or "transparency" in image.info:
        rgba = image.convert("RGBA")
        background = Image.new("RGB", rgba.size, "white")
        background.paste(rgba, mask=rgba.getchannel("A"))
        return background
    return image.convert("RGB")


def preflight(
    specs: list[FigureSpec], png_dir: Path, allow_upscale: bool
) -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []
    for spec in specs:
        source = png_dir / spec.png_file
        if not source.is_file():
            raise FileNotFoundError(f"Missing source PNG for Figure {spec.number}: {source}")

        with Image.open(source) as image:
            source_width, source_height = image.size
        scale = spec.target_width_px / source_width
        if scale > 1.0001 and not allow_upscale:
            raise ValueError(
                f"Figure {spec.number} would be upscaled from {source_width}px to "
                f"{spec.target_width_px}px. Supply a higher-resolution PNG or use "
                "--allow-upscale explicitly."
            )

        rows.append(
            {
                "spec": spec,
                "source": source,
                "source_width": source_width,
                "source_height": source_height,
                "scale": scale,
            }
        )
    return rows


def build(
    manifest: Path,
    allow_upscale: bool = False,
    keep_stale: bool = False,
) -> list[dict[str, str]]:
    specs = load_manifest(manifest)
    figures_dir = manifest.parent
    png_dir = figures_dir / "png"
    tiff_dir = figures_dir / "tiff"
    tiff_dir.mkdir(parents=True, exist_ok=True)
    inputs = preflight(specs, png_dir, allow_upscale)
    report_rows: list[dict[str, str]] = []

    with tempfile.TemporaryDirectory(prefix=".tiff_build_", dir=figures_dir) as temp_name:
        temp_dir = Path(temp_name)
        for item in inputs:
            spec = item["spec"]
            assert isinstance(spec, FigureSpec)
            source = item["source"]
            assert isinstance(source, Path)
            source_width = int(item["source_width"])
            source_height = int(item["source_height"])
            scale = float(item["scale"])
            target_height = max(1, round(source_height * scale))
            output = temp_dir / spec.tiff_file

            with Image.open(source) as image:
                converted = flatten_to_rgb(image)
                if converted.size != (spec.target_width_px, target_height):
                    converted = converted.resize(
                        (spec.target_width_px, target_height),
                        resample=Image.Resampling.LANCZOS,
                    )
                converted.save(
                    output,
                    format="TIFF",
                    compression="tiff_lzw",
                    dpi=(spec.dpi, spec.dpi),
                )

            report_rows.append(
                {
                    "number": str(spec.number),
                    "figure_id": spec.figure_id,
                    "png_file": spec.png_file,
                    "tiff_file": spec.tiff_file,
                    "source_pixels": f"{source_width}x{source_height}",
                    "tiff_pixels": f"{spec.target_width_px}x{target_height}",
                    "scale_percent": f"{scale * 100:.2f}",
                    "dpi": str(spec.dpi),
                    "review_status": spec.review_status,
                    "source_sha256": sha256(source),
                    "tiff_sha256": sha256(output),
                }
            )

        if not keep_stale:
            for old_output in tiff_dir.iterdir():
                if old_output.is_file() and GENERATED_TIFF_PATTERN.fullmatch(old_output.name):
                    old_output.unlink()

        for built_output in temp_dir.iterdir():
            destination = tiff_dir / built_output.name
            if destination.exists():
                destination.unlink()
            shutil.move(str(built_output), destination)

    report_path = figures_dir / "figure_build_report.csv"
    with report_path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(report_rows[0]))
        writer.writeheader()
        writer.writerows(report_rows)

    return report_rows


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Build journal TIFF figures from the semantic PNG figure manifest."
    )
    parser.add_argument("--manifest", type=Path, default=DEFAULT_MANIFEST)
    parser.add_argument(
        "--allow-upscale",
        action="store_true",
        help="Allow low-resolution PNGs to be enlarged. This is disabled by default.",
    )
    parser.add_argument(
        "--keep-stale",
        action="store_true",
        help="Do not remove obsolete generated TIFFs from figures/tiff.",
    )
    args = parser.parse_args()

    try:
        rows = build(args.manifest.resolve(), args.allow_upscale, args.keep_stale)
    except Exception as exc:
        print(f"ERROR: {exc}")
        return 1

    print(f"Built {len(rows)} TIFF figures.")
    print(f"Manifest: {args.manifest.resolve()}")
    for row in rows:
        print(
            f"Figure {int(row['number']):02d}  {row['figure_id']:<38} "
            f"{row['source_pixels']:>12} -> {row['tiff_pixels']:<12} "
            f"({row['scale_percent']}%)"
        )
    print(f"Report: {args.manifest.resolve().parent / 'figure_build_report.csv'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
