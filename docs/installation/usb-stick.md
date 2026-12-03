# USB stick layout

FAT32 stick. Put this tree under `openvario/` for map updates, file transfer,
package updates (local `repo/`), and recovery images.

## Requirements

- Filesystem: **FAT32**
- Directory tree under `openvario/`

## Directory tree

```text
/
└── openvario/
    ├── maps/
    ├── repo/
    ├── download/
    │   └── xcsoar/
    ├── upload/
    │   └── xcsoar/
    ├── igc/
    └── images/
```

| Directory   | Purpose                                                         |
| ----------- | --------------------------------------------------------------- |
| `maps/`     | Map files (`*.xcm` or compiled `.ipk`) for **Update Maps**      |
| `repo/`     | Local opkg mirror for incremental **Update System**             |
| `download/` | Files copied from the device (for example IGC under `xcsoar/`)  |
| `upload/`   | Files copied to the device (the whole tree goes to XCSoar home) |
| `igc/`      | IGC flight logs copied by **Download IGC**; created on demand   |
| `images/`   | SD images for recovery / **Flash SD Card**                      |

## Preparing the stick

- **Firmware images:** place `.img.gz` files from
  [GitHub Releases](https://github.com/Openvario/OpenVario/releases) in
  `openvario/images/`. Current recovery menus list every `O*V*-*.gz` file, so
  `OV-5.1.0-CB2-CH57.img.gz` and the older `OpenVario-linux-*.img.gz` names
  both work. The legacy Cubieboard recovery `ov-recovery.itb` from the FTP
  archive only lists `OpenVario-linux*.gz` — rename the image for that one.
  The `.wic.bz2` images for the Raspberry CM4 are written to SD on a PC
  ([Write the SD card](../installation/write-sd-card.md)); the stick menu
  cannot flash them.
- **Recovery boot file (Cubieboard classic recovery):** place
  `ov-recovery.itb` in `openvario/` (the directory itself). The file is in
  this repository: [ov-recovery.itb](../files/recovery/ov-recovery.itb).
- **Package repository:** the FTP `opkg/` tree is empty. Flash a full image
  from GitHub, or supply a local `repo/` mirror.

## Related

- [Update and recovery](update-and-recovery.md)
- [File transfer](../user-guide/file-transfer.md)
