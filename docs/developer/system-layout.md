# System layout

This page describes how an OpenVario system is laid out on its boot medium
(SD card, or the eMMC on the Compute Module 4), the boot and service
flow, and the scripts that run on the device. All paths refer to
[meta-openvario](https://github.com/Openvario/meta-openvario)
(`scarthgap` branch).

## Storage layout

The image built by `classes/sdcard_image-openvario.bbclass` is written to
the whole device with `dd`. It uses an MSDOS partition table on
`/dev/mmcblk0`:

```text
0 KiB                  2 MiB             +40 MiB           end of image
┌────────────────────────┬────────────────┬─────────────────┐
│ SPL + U-Boot (raw)     │ p1: boot FAT32 │ p2: rootfs ext4 │
└────────────────────────┴────────────────┴─────────────────┘
```

- **SPL and U-Boot** sit before the first partition, raw at offset 8 KiB
  (`dd ... seek=8`). On the Allwinner-based Cubieboard 2 this is the
  combined sunxi SPL/U-Boot; there is no separate loader partition.
- **p1, boot** is a FAT32 partition of 40 MiB (`BOOT_SPACE`) with the
  volume label `OV-<machine>`. It holds the kernel (`zImage`), the device
  tree blobs, `script.bin` (pinmux/fex), `boot.scr`, the boot
  configuration `config.uEnv`, boot logos, and `image-version-info`,
  which names the installed image (see
  [release rules](release-rules.md)).
- **p2, rootfs** is an ext4 partition holding the read-only system: the
  Yocto root filesystem with XCSoar, the OV menu, sensord, variod, and the
  scripts below.

The distributed image contains only these two partitions. The **data
partition** is created on first boot (see below).

On the Raspberry Pi CM4 machines (`ov-cm4-*`), the variant class
`sdcard_image-ov-rpi.bbclass` builds a similar image: a larger FAT boot
partition (98 MiB) with the Raspberry Pi firmware files, and an ext3
rootfs. The loader code before p1 is not needed there; the SoC ROM reads
the boot partition directly.

## The data partition

The data partition is `/dev/mmcblk0p3`, an ext4 filesystem mounted at
`/home/root/data`. It is created at first boot by
`ov-data-storage.service`:

- `create_datapart.sh` starts a new partition 3 at sector 2359296
  (1.2 GB) and extends it to the end of the card, so the rootfs has room
  to grow before that point.
- After the partition exists, `ov-data-storage.sh` mounts it and creates
  the standard directory layout. If the filesystem is damaged it first
  tries `e2fsck -p`, and formats the partition only when it cannot be
  mounted at all. Data that must survive a firmware update is stored
  here; keep backups outside the device.

The canonical paths are defined in
`/usr/libexec/openvario/paths.sh` (`recipes-apps/ov-data-storage/files/paths.sh`).
Every other script sources this file instead of hardcoding locations:

| Path                                         | Content                                     |
| -------------------------------------------- | ------------------------------------------- |
| `/home/root/data/OpenSoarData`, `XCSoarData` | Flight data, maps, IGC logs                 |
| `.../OpenVario/system`                       | Persistent state of system services         |
| `.../OpenVario/system/connman`               | Network (Wi-Fi) state                       |
| `.../OpenVario/system/sensord`, `variod`     | Daemon configuration                        |
| `.../OpenVario/system/touchscreen`           | Touch calibration data                      |
| `.../OpenVario/settings`                     | User settings (display, main app, services) |

## Boot and service flow

After U-Boot loads the kernel, systemd brings up the system in this
order:

1. `ov-data-storage.service` prepares and mounts the data partition (and,
   as a field diagnostic, sources `ov-debug-hook.sh` from a mounted USB
   stick if one is present).
2. `ov-persistence@<service>` instances restore the state of individual
   services (connman, dropbear, sensord, variod, touchscreen) from the
   data partition into `/etc`.
3. `ov-system-init.service` performs one-time initialisation on new
   images.
4. `ov-system-settings-sync` copies changed settings back to the data
   partition, driven by path and timer units, and rebuilds
   `/boot/config.uEnv` from the stored settings on shutdown.
5. Finally the main application starts, normally the OV menu
   (`ovmenu-ng.service`), which launches XCSoar or OpenSoar.

Calibration, Wi-Fi credentials, and display settings survive a firmware
update because they are stored on the data partition, not in the rootfs.

## Key scripts

All of these are packaged by meta-openvario under `recipes-apps/` and
installed in `/usr/bin`:

| Script                                                                                         | Recipe                                   | Purpose                                                                                                                                                                                                              |
| ---------------------------------------------------------------------------------------------- | ---------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `ovmenu-ng.sh`                                                                                 | `ovmenu-ng`                              | The on-device menu. Starts and stops the main application, offers shutdown, tools, and firmware upgrade. A variant `ovmenu-ng-opensoar.sh` defaults to OpenSoar.                                                     |
| `fw-upgrade.sh`                                                                                | `ovmenu-ng-skripts`                      | Prepares a firmware upgrade from a USB stick: detects the installed image, saves settings to `recover_data/upgrade.cfg`, stages `ov-recovery.itb`, and reboots into the recovery environment.                        |
| `ovmenu-recovery.sh`                                                                           | `ovmenu-recovery`                        | The recovery menu (started by U-Boot from the `ov-recovery.itb` image). Backs up and restores, writes a new image to the card (`UpdateAll` = whole card, `UpdateuBoot` = first MiB), and creates the data partition. |
| `update-system-config.sh`                                                                      | `ovmenu-ng-skripts`                      | Migrates system configuration between old and new firmware layouts during an upgrade.                                                                                                                                |
| `transfer-system.sh`, `transfers.sh`                                                           | `ovmenu-ng-skripts`                      | Move flights and data between the device and a USB stick.                                                                                                                                                            |
| `system-info.sh`                                                                               | `ovmenu-ng-skripts`                      | Shows hardware and firmware information in the menu.                                                                                                                                                                 |
| `touchscreen-calibration`, `sensor-calibration`, `sensor-initialization`, `system-information` | `ov-system-tools`, `xcsoar-system-tools` | The calibration and diagnostics tools reachable from the OV menu.                                                                                                                                                    |

## Firmware upgrade flow

The upgrade path is split across two scripts so that a power loss cannot
leave the device unbootable:

1. `fw-upgrade.sh` (running system) finds the image file on the USB stick
   (name pattern `O*V*-*.gz`, see
   [release rules](release-rules.md)), compares the hardware and firmware
   version of the running and the target image, saves the current
   settings into `recover_data/upgrade.cfg`, and stages
   `ov-recovery.itb`. On very old base firmware it additionally patches
   the bootloader area, keeping a backup of the old loader in
   `recover_data/`.
2. The device reboots into the recovery system. U-Boot boots
   `ov-recovery.itb`, a small initramfs with `ovmenu-recovery.sh`.
3. The recovery menu writes the new image to the card. Before that, it
   backs up the data directories on request; `update-system-config.sh`
   restores the saved settings into the new rootfs afterwards, following
   the `UPGRADE_TYPE` recorded in `upgrade.cfg` (old-to-new, new-to-new,
   and the downgrade paths).

This replaces the legacy flow that copied a per-machine
`ov-recovery.itb` from the USB stick; newer images ship the ITB in
`/usr/bin` (tracked in
[meta-openvario#477](https://github.com/Openvario/meta-openvario/issues/477)).
