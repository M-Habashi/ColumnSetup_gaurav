from __future__ import annotations

import sys
from pathlib import Path

from PIL import Image


def format_table(rows: list[dict[str, str]]) -> str:
    headers = ["PNG", "Source Px", "TIFF Px", "Scale %", "Status"]
    widths = {header: len(header) for header in headers}

    for row in rows:
        for header in headers:
            widths[header] = max(widths[header], len(row[header]))

    def fmt_row(values: dict[str, str] | list[str]) -> str:
        if isinstance(values, dict):
            cells = [values[header] for header in headers]
        else:
            cells = values
        return " | ".join(cell.ljust(widths[header]) for cell, header in zip(cells, headers))

    separator = "-+-".join("-" * widths[header] for header in headers)
    lines = [fmt_row(headers), separator]
    lines.extend(fmt_row(row) for row in rows)
    return "\n".join(lines)


def main() -> int:
    if len(sys.argv) != 5:
        print("Usage: png_to_tiff_report.py <png_dir> <tiff_dir> <print_width_in> <dpi>")
        return 1

    png_dir = Path(sys.argv[1]).resolve()
    tiff_dir = Path(sys.argv[2]).resolve()
    print_width_in = float(sys.argv[3])
    dpi = int(sys.argv[4])
    target_width_px = round(print_width_in * dpi)

    png_files = sorted(png_dir.glob("*.png"))
    if not png_files:
        print(f"No PNG files found in {png_dir}")
        return 0

    tiff_dir.mkdir(parents=True, exist_ok=True)
    rows: list[dict[str, str]] = []

    for png_path in png_files:
        with Image.open(png_path) as image:
            source_width, source_height = image.size
            scale_factor = target_width_px / source_width
            target_height_px = max(1, round(source_height * scale_factor))

            resized = image.resize((target_width_px, target_height_px), resample=Image.Resampling.LANCZOS)
            converted = resized.convert("RGBA" if "A" in resized.getbands() else "RGB")

            output_path = tiff_dir / f"{png_path.stem}.tiff"
            converted.save(
                output_path,
                format="TIFF",
                compression="tiff_lzw",
                dpi=(dpi, dpi),
            )

        status = "Exact"
        if scale_factor < 1:
            status = "Downscaled"
        elif scale_factor > 1:
            status = "Upscaled"

        rows.append(
            {
                "PNG": png_path.name,
                "Source Px": f"{source_width}x{source_height}",
                "TIFF Px": f"{target_width_px}x{target_height_px}",
                "Scale %": f"{scale_factor * 100:.2f}%",
                "Status": status,
            }
        )

    print(f"Converted {len(rows)} PNG file(s) to TIFF in {tiff_dir}")
    print()
    print(
        "Scaling criteria: target printed width = "
        f"{print_width_in:.2f} in, target DPI = {dpi}, so target width = {target_width_px} px."
    )
    print(
        "Interpretation: a scale factor below 100% is good for resolution because the source image exceeds the requirement and is being downscaled."
    )
    print()
    print(format_table(rows))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
