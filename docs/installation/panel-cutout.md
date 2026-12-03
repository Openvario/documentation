# Panel cutout

Housings differ by display size and are not interchangeable. Measure the unit
to be installed ([Variants](../manufacturing/variants.md)) before cutting.

**W × H** is the front-face aperture of the housing; **D** is the case depth
behind the panel. Reserve the full case depth — not the front-plate
thickness alone.

## Print the template

1. Download the template for the installed variant (table below).
2. Print it on A4 with **Actual size / 100 %** — never fit-to-page.
3. Measure the **100 mm bar** on the print; reprint if it deviates.
4. Check the outline against the physical unit.
5. Cut along the solid outline and drill the four holes on the crosshairs.
   Open the cutout slightly ([Tolerance](#tolerance)).

Each A4 sheet shows the outer cut line, the screen aperture, the drill holes
on center crosshairs, and the overall dimensions.

| Variant       | Front cutout W × H (mm) | Screen aperture (mm)            | Drills   | Template                                                                                      |
| ------------- | ----------------------- | ------------------------------- | -------- | --------------------------------------------------------------------------------------------- |
| 5.7″ (57lvds) | 133.40 × 104.83         | 116.95 × 88.03                  | 4× Ø2.03 | [PDF](figures/cutouts/cutout-57lvds.pdf) · [SVG](figures/cutouts/cutout-57lvds.svg)           |
| 4.3″ (43rgb)  | 126.50 × 72.50          | 100.99 × 59.75                  | 4× Ø2.68 | [PDF](figures/cutouts/cutout-43rgb.pdf) · [SVG](figures/cutouts/cutout-43rgb.svg)             |
| 7″ classic    | 169.00 × 106.50         | follow the original front frame | 4× Ø2.00 | [PDF](figures/cutouts/cutout-7in-classic.pdf) · [SVG](figures/cutouts/cutout-7in-classic.svg) |

Templates and the detailed numbers in
[measurements.md](figures/cutouts/measurements.md) are generated from STL/DXF
slices by
[tools/make_cutouts.py](https://github.com/Openvario/documentation/blob/master/tools/make_cutouts.py);
rerun it with `--pdf` after changing the geometry.

## Case depth behind the panel

Allow the full **D**, plus space for connectors, hoses, microSD access, and
the [panel USB](power.md#panel-usb) extension.

| Housing                              | D (mm)     |
| ------------------------------------ | ---------- |
| 5.7″ aluminium front plate           | 10         |
| 5.7″ open 3D-print kit               | ≈62        |
| 5.7″ production sheet-metal (SteFly) | ≈80        |
| 4.3″ front plate / full case         | 4.8 / ≈103 |
| Classic 7″                           | 80.2       |

CH70/PQ70 housings are not published on the FTP archive — measure the
installed unit.

![5.7″ OpenVario photographs](figures/ov-57-photos.png)

![5.7″ 3D-printed housing](figures/ov-57-3d-print-housing.jpg)

CAD reference: [FreeCAD model](../files/OV_Flight_Computer.FCStd).

## Tolerance

The CAD outline matches the housing. Open the cutout slightly:

| Practice            | Clearance                          |
| ------------------- | ---------------------------------- |
| SteFly CNC          | ≈**0.17 mm** outward mill offset   |
| Typical             | ≈**0.15–0.2 mm** per side          |
| Paint after cutting | Additional **0.1–0.3 mm** per side |

## Clearance behind the panel

Keep the space behind the cutout free for the full case depth **D**
([Case depth](#case-depth-behind-the-panel)) and the
[panel USB](power.md#panel-usb) jack. Screw centres must match the template;
do not enlarge the main cutout to correct screw-hole error.

Previous: [System planning](system-planning.md). Next:
[Power and fuses](power.md) → [Pneumatics](pneumatics.md).
