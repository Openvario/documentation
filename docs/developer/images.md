# Software images

meta-openvario builds four system images and two generations of recovery
images. This page describes what each one contains, which machine it is
built for, and how the recovery images are assembled. The image file
naming that release automation depends on is in
[release rules](release-rules.md).

## System images

All images are defined in `recipes-core/images/` and share
`openvario-base-image.bb`:

| Image recipe                 | `IMAGE_TYPE` | Contents                                                                                                                                                      |
| ---------------------------- | ------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `openvario-base-image.bb`    | —            | Bootable base: dropbear SSH, SFTP, feed configuration, Wi-Fi firmware, tslib, nano. No soaring application.                                                   |
| `openvario-image.bb`         | `""`         | The stable pilot image: XCSoar and OpenSoar with the xcsoar menu, profiles, and the default map, plus sensord, variod, the OV menu, and the calibration tool. |
| `openvario-image-testing.bb` | `-testing`   | Same as the stable image but with the testing variants of XCSoar and OpenSoar, the XCSoar tool examples, and the tslib tests.                                 |
| `openvario-image-develop.bb` | `-develop`   | A development image: XCSoar (no OpenSoar), plus `dtc`, `i2c-tools`, and `raspi-gpio` for debugging hardware.                                                  |

The `-testing` and `-develop` suffixes appear in the image file name, so
an `OV-*-testing` file can be flashed exactly like a stable one (see
[writing the SD card](../installation/write-sd-card.md)). The
`IMAGE_ROOTFS_SIZE` of the application images is 475136 KiB, which
leaves the space before the first-boot data partition (see
[system layout](system-layout.md)).

## Recovery images

The recovery environment is what U-Boot boots from `ov-recovery.itb`
during a firmware upgrade (see [system layout](system-layout.md)). There
are two generations:

- **Legacy (1.0).** `openvario-recovery-image` builds a full
  recovery rootfs that was shipped as a per-machine `ov-recovery.itb` on
  the USB stick. Newer images ship their own ITB instead; replacing the
  USB-stick copy is tracked in
  [meta-openvario#477](https://github.com/Openvario/meta-openvario/issues/477).
- **2.0.** `openvario-recovery-initramfs_2.0.bb` builds a small
  initramfs with busybox, `e2fsck`/`mke2fs`, `pv`, udev, and
  `ovmenu-recovery`. `openvario-recovery-image_2.0.bb` then assembles a
  FIT image (`ov-recovery.itb`) from three artifacts using
  `openvario-recovery.its` and `mkimage`:

  ```text
  ov-recovery.itb
  ├── kernel (uImage)
  ├── openvario.dtb   (the DTB of the target machine)
  └── initramfs.cpio.gz
  ```

  The packaged recipe `ov-recovery-itb` installs this ITB as
  `/usr/bin/ov-recovery.itb` in the main image, so the device always
  boots the recovery system that matches its own machine.

## Machines

A machine configuration in `conf/machine/` selects the CPU board, the
display device tree, and the machine name that appears in the image file
name. All Cubieboard 2 machines share `ov-cubieboard2.inc`, all CM4
machines share `ov-rpi4-64.inc`; the differences between displays are in
the device trees under `recipes-kernel/linux/files/`.

| Machine                                     | CPU board        | Display / device tree             | Notes                                               |
| ------------------------------------------- | ---------------- | --------------------------------- | --------------------------------------------------- |
| `ov-cb2-am43`                               | Cubieboard 2     | 4.3″ Ampire (`am43`)              |                                                     |
| `ov-cb2-am70s`                              | Cubieboard 2     | 7″ Ampire (`am70s`)               | `-s` UART wiring                                    |
| `ov-cb2-ch57` / `-ch57s`                    | Cubieboard 2     | 5.7″ Texim (`ch57`)               |                                                     |
| `ov-cb2-ch70` / `-ch70s`                    | Cubieboard 2     | 7″ Texim high-brightness (`ch70`) |                                                     |
| `ov-cb2-pq70`                               | Cubieboard 2     | 7″ Pixel Qi (`pq70`)              |                                                     |
| `ov-hdmi`                                   | Cubieboard 2     | HDMI output                       | Development variant                                 |
| `ov-cm4-ch57`, `ov-cm4-ch70`, `ov-cm4-pq70` | Raspberry Pi CM4 | As the CB2 variants               | Adds `max98357a` sound and `ads7846` touch overlays |
| `ov-rpi4`, `ov-rpi4-64`                     | Raspberry Pi 4   | HDMI                              | Development only, not for production hardware       |

The display names refer to the panels listed in
[variants](../manufacturing/variants.md). The `-s` machines use a
connectorboard revision with a different sensorboard UART pin
assignment; the difference is entirely in the device tree.

To add support for a new panel you normally need a new device tree, a new
`conf/machine/*.conf` that selects it, and an overlay for the CM4
machines. The recovery image builds per machine automatically, because
its recipe copies the DTB of the machine it is built for (see the release
rules for the machine name format the upgrade tooling expects).
