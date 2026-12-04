# Developer guide

This section covers building the OpenVario software image and the release
rules the build and the on-device upgrade tooling depend on:

- [Building a software image](build-image.md) — the Docker-based Yocto build
- [How the layer extends Yocto](yocto-structure.md) — where distro policy,
  machines, kernel config, and packages live in meta-openvario
- [Software images](images.md) — stable, testing, and develop images,
  the recovery ITB, and the machine configurations
- [System layout](system-layout.md) — partitions, boot flow, data
  storage, and the scripts on the device
- [Sensord and variod](daemons.md) — the air-data daemons and their
  configuration
- [OpenVario protocol](protocol.md) — the `$POV` NMEA sentences between
  sensord, variod, and XCSoar
- [Settings and persistence](settings-and-persistence.md) — how settings
  survive upgrades, and how the scripts are tested
- [Release rules](release-rules.md) — image file names, version scheme, and
  what `fw-upgrade.sh` expects
- [Repositories](repositories.md) — what lives where across the project

The legacy developer documentation remains as a PDF in `legacy/dev_openvario/`
(see the [repository README](https://github.com/Openvario/documentation#readme)).

Project sources and issue trackers: [Manufacturing](../manufacturing/README.md).
