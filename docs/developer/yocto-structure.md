# How the layer extends Yocto

An OpenVario image is a Yocto/OpenEmbedded build. The base system comes from
the upstream layers that the [OpenVario](https://github.com/Openvario/OpenVario)
build repository pins as submodules — openembedded-core, meta-openembedded,
meta-arm, meta-raspberrypi, meta-sunxi, meta-rauc. The
[meta-openvario](https://github.com/Openvario/meta-openvario) layer adds only
what is OpenVario-specific: hardware definitions, project policy, and the
project's own packages. Nothing in the upstream layers is forked; the layer
adds, extends, and overrides.

This page explains where each kind of modification lives, so a new layer
change has an obvious home.

## Layer layout

```text
meta-openvario/
├── conf/
│   ├── layer.conf                 layer registration and priority
│   ├── distro/ovlinux.conf        the ovlinux distribution policy
│   └── machine/*.conf             one machine per hardware variant
├── classes/
│   ├── sdcard_image-openvario.bbclass
│   ├── sdcard_image-ov-rpi.bbclass
│   └── compose_image-version-suffix.bbclass
├── recipes-apps/                  project software (daemons, menu, XCSoar)
├── recipes-core/                  images, initramfs, base-files/feed config
├── recipes-kernel/                kernel recipes, config fragments, DTS
├── recipes-bsp/                   U-Boot
├── recipes-graphics/              display support
├── recipes-debloat/               package removals
├── recipes-multimedia/, recipes-support/
└── tests/system-tools/            shell tests for the system tools
```

## The three modification mechanisms

### 1. Configuration: the `ovlinux` distro

`conf/distro/ovlinux.conf` is the layer's policy file. It sets the
distribution identity and the conventions everything else depends on:

- `DISTRO = "ovlinux"`, `DISTRO_NAME = "OpenVario Linux"`
- the image file name scheme,
  `IMAGE_NAME = "OV-${IMAGE_VERSION_SUFFIX}-${SHORT_OV_MACHINE}${IMAGE_TYPE}"`
  (see [release rules](release-rules.md))
- the opkg feed configuration, including the USB stick feed
  (`file:///usb/usbstick/openvario/repo`)
- preferred providers and versions

A build selects it with `DISTRO=ovlinux`; selecting a different distro gives a
generic Linux without the OpenVario policy.

### 2. Hardware: machine definitions

Each hardware variant is one `conf/machine/*.conf`:

- `ov-cb2-<display>.conf` for Cubieboard 2 (optionally `-s` for the DS2
  adapter board), `ov-cm4-<display>.conf` for the Raspberry Pi CM4
- shared parts live in includes (`ov-cubieboard2.inc`, `ov-raspberrypi4.inc`)
- each machine sets `SHORT_OV_MACHINE` (e.g. `CB2-CH57`) — the token the image
  file name and the device menus rely on — and selects its device tree

The machine definitions reference device trees and kernel configuration that
live next to the kernel recipe (below).

### 3. Packages: recipes and appends

New software is a recipe in `recipes-apps/<name>/`:

- one `.inc` with the shared metadata and one versioned `.bb` per variant, for
  example `sensord.inc` with `sensord_0.3.5.bb` (release) and
  `sensord-testing_git.bb` (tracking upstream `master`)
- `recipes-apps/xcsoar/` and `recipes-apps/opensoar/` package the flight
  software from upstream; the OV menu and its scripts
  (`ovmenu-ng`, `ovmenu-ng-skripts`, `ovmenu-recovery`) are packaged the same
  way as the project daemons (`ov-data-storage`, `ov-persistence`,
  `ov-system-init`, `ov-system-tools`)

Upstream recipes are adjusted with `.bbappend` files instead of edits. The
[linux-firmware append](https://github.com/Openvario/meta-openvario/blob/scarthgap/recipes-kernel/linux-firmware/linux-firmware_%.bbappend)
(`linux-firmware_%.bbappend` — the `%` matches any version) repartitions the
upstream firmware package so the image ships only the firmware it needs.
`distro-feed-configs.bbappend` adds the USB stick feed configuration.

## The kernel recipe as a worked example

`recipes-kernel/linux/linux-openvario_6.12.79.bb` builds the Cubieboard
kernel. Its `files/` directory shows every kind of kernel customization:

| File                                                      | Kind                                                       |
| --------------------------------------------------------- | ---------------------------------------------------------- |
| `cubieboard2/defconfig`                                   | base kernel configuration                                  |
| `cubieboard2/wifi.cfg`, `bluetooth.cfg`, `usbhost.cfg`, … | config fragments per topic, merged on top of the defconfig |
| `cubieboard2/ov-cb2-ch70.dts`, …                          | one device tree per machine                                |
| `0001-ARM-dts-overlays-add-openvario-overlay.patch`       | a patch carried by the layer                               |

The Raspberry Pi CM4 uses its own recipe (`linux-ov-rpi_6.12.bb`) with the
same fragment pattern under `files/rpi/`.

## Images

`recipes-core/images/` defines what gets installed:

- `openvario-base-image.bb` — the common package set
- `openvario-image.bb` — the production image, plus
  `openvario-image-testing.bb` and `openvario-image-develop.bb` variants
- `openvario-recovery-image_2.0.bb` and the initramfs recipe — the recovery
  system ([update and recovery](../installation/update-and-recovery.md))

The SD card image classes (`classes/sdcard_image-openvario.bbclass`) assemble
the bootable card image and produce the `OV-<version>-<machine>.img.gz` file
name.

## Where a change goes

| Change                              | Home                                                                   |
| ----------------------------------- | ---------------------------------------------------------------------- |
| New display or board variant        | `conf/machine/*.conf` + a device tree in `recipes-kernel/linux/files/` |
| Kernel option (a driver, a setting) | a config fragment in `recipes-kernel/linux/files/<machine>/`           |
| New daemon or tool on the image     | a recipe in `recipes-apps/`, added to `openvario-image.bb`             |
| Different firmware set              | `recipes-kernel/linux-firmware/linux-firmware_%.bbappend`              |
| Release naming or feeds             | `conf/distro/ovlinux.conf`                                             |

For changes that belong in the daemons themselves (sensord, variod), work
happens in their own repositories — the layer only packages them.
