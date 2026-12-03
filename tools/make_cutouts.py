#!/usr/bin/env python3
"""Generate 1:1 panel cutout templates (SVG + PDF, A4 landscape).

Geometry comes from the FTP STL/DXF slices documented in
docs/installation/figures/cutouts/measurements.md. Origin is the
bottom-left of the front-frame envelope; SVG/PDF use mm throughout.

Run from the repository root:
    .venv-site/bin/python tools/make_cutouts.py   # SVG only
    tools/make_cutouts.py --pdf                   # SVG + PDF (needs inkscape)
"""

import argparse
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "docs" / "installation" / "figures" / "cutouts"

# A4 landscape, mm
PAGE_W, PAGE_H = 297.0, 210.0
MARGIN_X, MARGIN_Y = 20.0, 27.0  # envelope top-left at (MARGIN_X, MARGIN_Y)

# Per variant: outer W x H, corner radius, aperture (x, y_top, w, h) in
# envelope coords with y measured from the TOP of the envelope, drill
# holes [(cx, cy, dia)] with y from the top, and title-block text.
# Derived from the STL/DXF slices in measurements.md.
VARIANTS = {
    "57lvds": {
        "title": "OpenVario 5.7\u2033 (57lvds) \u2014 panel cutout",
        "outer": (133.40, 104.83),
        "corner_r": 1.5,
        "aperture": (5.86, 7.11, 116.95, 88.03),
        "aperture_label": "screen aperture 116.95 \u00d7 88.03",
        "holes": [
            (126.19, 98.57, 2.03),
            (2.55, 98.56, 2.03),
            (2.53, 3.82, 2.03),
            (126.22, 3.80, 2.03),
        ],
        "hole_label": "4\u00d7 \u00d82.03 drill",
        "source": "slice of 5,7_Front_Alu.stl in docs/files/variants/57lvds/57lvds_housing.zip",
    },
    "43rgb": {
        "title": "OpenVario 4.3\u2033 (43rgb) \u2014 panel cutout",
        "outer": (126.50, 72.50),
        "corner_r": 11.0,
        "aperture": (12.75, 8.82, 100.99, 59.75),
        "aperture_label": "screen aperture 100.99 \u00d7 59.75",
        "holes": [
            (121.46, 58.49, 2.68),
            (4.96, 58.49, 2.68),
            (121.46, 13.99, 2.68),
            (4.96, 13.24, 2.68),
        ],
        "hole_label": "4\u00d7 \u00d82.68 drill",
        "source": "slice of Frontcover.stl in docs/files/variants/43rgb/43rgb_housing.zip",
    },
    "7in-classic": {
        "title": "OpenVario 7\u2033 classic \u2014 panel cutout",
        "outer": (169.00, 106.50),
        "corner_r": 0.0,
        "aperture": None,  # aperture not published; follows the original frame
        "aperture_label": "screen aperture: follow the original front frame",
        "holes": [
            (164.10, 101.30, 2.00),
            (4.90, 101.30, 2.00),
            (164.10, 5.20, 2.00),
            (4.90, 5.20, 2.00),
        ],
        "hole_label": "4\u00d7 \u00d82.00 drill",
        "source": "Openvario_Outside_Dimensions_20141103.dxf in docs/files/mechanics.tar.gz",
    },
}


def esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def build_svg(name: str, v: dict) -> str:
    ow, oh = v["outer"]
    ox, oy = MARGIN_X, MARGIN_Y  # envelope top-left on the page
    s = []
    s.append('<?xml version="1.0" encoding="UTF-8"?>')
    s.append(
        f'<svg xmlns="http://www.w3.org/2000/svg" '
        f'width="{PAGE_W}mm" height="{PAGE_H}mm" '
        f'viewBox="0 0 {PAGE_W} {PAGE_H}">'
    )
    s.append(
        '<style>text{font-family:DejaVu Sans,Arial,sans-serif;fill:#000}'
        '.cut{fill:none;stroke:#000;stroke-width:0.25}'
        '.aperture{fill:none;stroke:#0568c8;stroke-width:0.25;'
        'stroke-dasharray:2 1}'
        '.mark{stroke:#000;stroke-width:0.15}'
        '.dim{stroke:#000;stroke-width:0.1;fill:#000}'
        '.note{fill:#444}.red{fill:#c00;stroke:none}</style>'
    )
    s.append(f'<title>{esc(v["title"])}</title>')

    # Title block
    s.append(f'<text x="{ox}" y="12" font-size="4" font-weight="bold">'
             f'{esc(v["title"])}</text>')
    s.append(f'<text x="{ox}" y="17.5" font-size="2.6" class="note">'
             f'Outer cutout {ow:.2f} \u00d7 {oh:.2f} mm \u00b7 '
             f'{esc(v["aperture_label"])} \u00b7 {esc(v["hole_label"])}</text>')

    # Envelope (the line to cut along)
    r = v["corner_r"]
    s.append(f'<rect class="cut" x="{ox}" y="{oy}" width="{ow}" '
             f'height="{oh}" rx="{r}" ry="{r}"/>')

    # Screen aperture
    if v["aperture"]:
        ax, ay, aw, ah = v["aperture"]
        s.append(f'<rect class="aperture" x="{ox + ax:.2f}" '
                 f'y="{oy + ay:.2f}" width="{aw:.2f}" height="{ah:.2f}"/>')

    # Drill holes with center crosshairs (for center punching)
    for cx, cy, dia in v["holes"]:
        X, Y, r_hole = ox + cx, oy + cy, dia / 2.0
        s.append(f'<circle class="cut" cx="{X:.2f}" cy="{Y:.2f}" '
                 f'r="{r_hole:.2f}"/>')
        e = r_hole + 1.8
        s.append(f'<line class="mark" x1="{X - e:.2f}" y1="{Y:.2f}" '
                 f'x2="{X + e:.2f}" y2="{Y:.2f}"/>')
        s.append(f'<line class="mark" x1="{X:.2f}" y1="{Y - e:.2f}" '
                 f'x2="{X:.2f}" y2="{Y + e:.2f}"/>')

    # Overall width dimension above the envelope
    dy = oy - 2.5
    s.append(f'<g class="dim" font-size="2.6">'
             f'<line x1="{ox}" y1="{dy}" x2="{ox + ow}" y2="{dy}"/>'
             f'<line x1="{ox}" y1="{dy - 1.2}" x2="{ox}" y2="{dy + 1.2}"/>'
             f'<line x1="{ox + ow}" y1="{dy - 1.2}" x2="{ox + ow}" '
             f'y2="{dy + 1.2}"/>'
             f'<text x="{ox + ow / 2}" y="{dy - 1}" text-anchor="middle">'
             f'{ow:.2f} mm</text></g>')
    # Overall height dimension right of the envelope
    dx = ox + ow + 3.5
    s.append(f'<g class="dim" font-size="2.6">'
             f'<line x1="{dx}" y1="{oy}" x2="{dx}" y2="{oy + oh}"/>'
             f'<line x1="{dx - 1.2}" y1="{oy}" x2="{dx + 1.2}" y2="{oy}"/>'
             f'<line x1="{dx - 1.2}" y1="{oy + oh}" x2="{dx + 1.2}" '
             f'y2="{oy + oh}"/>'
             f'<text x="{dx + 1.2}" y="{oy + oh / 2}" font-size="2.6" '
             f'text-anchor="middle" transform="rotate(90 {dx + 1.2} '
             f'{oy + oh / 2})">{oh:.2f} mm</text></g>')

    # 100 mm verification bar below the envelope
    bar_y = oy + oh + 8
    s.append(f'<g class="dim" font-size="2.6">'
             f'<line x1="{ox}" y1="{bar_y}" x2="{ox + 100}" y2="{bar_y}" '
             f'stroke-width="0.3"/>')
    for i in range(0, 101, 10):
        t = 2.0 if i % 50 == 0 else 1.2
        s.append(f'<line x1="{ox + i}" y1="{bar_y - t}" '
                 f'x2="{ox + i}" y2="{bar_y}"/>')
    s.append(f'<text x="{ox + 50}" y="{bar_y + 3.2}" text-anchor="middle">'
             f'100 mm \u2014 measure this bar after printing; '
             f'reprint at 100 % if it deviates</text></g>')
    # 50 mm vertical verification bar right of the envelope
    bar_x = dx + 10
    s.append(f'<g class="dim" font-size="2.6">'
             f'<line x1="{bar_x}" y1="{oy}" x2="{bar_x}" y2="{oy + 50}" '
             f'stroke-width="0.3"/>')
    for i in range(0, 51, 10):
        t = 2.0 if i % 50 == 0 else 1.2
        s.append(f'<line x1="{bar_x - t}" y1="{oy + i}" '
                 f'x2="{bar_x}" y2="{oy + i}"/>')
    s.append(f'<text x="{bar_x + 1.4}" y="{oy + 25}" font-size="2.6" '
             f'text-anchor="middle" transform="rotate(90 {bar_x + 1.4} '
             f'{oy + 25})">50 mm</text></g>')

    # Footer notes
    foot = oy + oh + 15
    s.append(f'<text x="{ox}" y="{foot}" font-size="2.6" class="note">'
             f'Print at 100 % / \u201cActual size\u201d (A4, no fit-to-page). '
             f'Cut along the solid outline; drill the 4 holes on the '
             f'crosshairs.</text>')
    s.append(f'<text x="{ox}" y="{foot + 4}" font-size="2.4" class="note">'
             f'Source: {esc(v["source"])}. Numbers: measurements.md. '
             f'Verify against the physical unit before cutting.</text>')
    s.append("</svg>")
    return "\n".join(s)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--pdf", action="store_true",
                    help="also convert each SVG to PDF via inkscape")
    args = ap.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    for name, v in VARIANTS.items():
        svg_path = OUT / f"cutout-{name}.svg"
        svg_path.write_text(build_svg(name, v), encoding="utf-8")
        print("wrote", svg_path.relative_to(ROOT))
        if args.pdf:
            pdf_path = OUT / f"cutout-{name}.pdf"
            subprocess.run(
                ["inkscape", str(svg_path),
                 "--export-type=pdf", f"--export-filename={pdf_path}"],
                check=True)
            print("wrote", pdf_path.relative_to(ROOT))


if __name__ == "__main__":
    main()
