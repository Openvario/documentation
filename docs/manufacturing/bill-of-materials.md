# Bill of materials

The BOMs are kept as CSV in this repository, one per board, in two revisions.
They were converted from the spreadsheets originally published on the FTP
archive (2014-11-27, 2016-05-30).

| Revision   | Flight computer                                       | Adapterboard                           | Connectorboard                           | Sensorboard                           | Housing                           |
| ---------- | ----------------------------------------------------- | -------------------------------------- | ---------------------------------------- | ------------------------------------- | --------------------------------- |
| 2014-11-27 | [CSV](bom/2014-11-27/openvario-7-flight-computer.csv) | [CSV](bom/2014-11-27/adapterboard.csv) | [CSV](bom/2014-11-27/connectorboard.csv) | [CSV](bom/2014-11-27/sensorboard.csv) | [CSV](bom/2014-11-27/housing.csv) |
| 2016-05-30 | [CSV](bom/2016-05-30/openvario-7-flight-computer.csv) | [CSV](bom/2016-05-30/adapterboard.csv) | [CSV](bom/2016-05-30/connectorboard.csv) | [CSV](bom/2016-05-30/sensorboard.csv) | [CSV](bom/2016-05-30/housing.csv) |

The 2016 revision supersedes 2014. Its differences include: the ADS1110
Farnell part number corrected to **1206859** (1135959 was wrong; the ADS1100
also works as an alternative), added alternate parts on the adapterboard, and
updated housing hardware. Confirm against the CSV for the board revision.

## Common across variants

Confirm against the CSV for the board revision:

- Cubieboard 2 or CM4
- Adapter board for the display
- Sensorboard (optional; see [Hardware options](../user-guide/hardware-options.md))
- Connectorboard (RJ45, power, audio)
- Case / plates, LCD + touch, hose barbs, speaker (4–32 Ω)
- Fuses: **1.5 A** main, **500 mA**/RJ45 ([Power](../installation/power.md))

[Schematics](schematics-and-pcb.md) · [Assembly](../assembly/README.md) ·
[Connectors](../user-guide/hardware-connectors.md)
