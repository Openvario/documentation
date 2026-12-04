# Repositories

The project is split across GitHub repositories by role. The image build ties
them together.

```text
OpenVario (build repository, release tags)
 └── submodules: bitbake, openembedded-core, meta-openembedded,
                 meta-arm, meta-raspberrypi, meta-sunxi, meta-rauc,
                 meta-openvario
```

## Image build

| Repository                                                          | Role                                                                                                                                                                                                                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| [OpenVario](https://github.com/Openvario/OpenVario)                 | The build repository. Pins every layer and upstream source as submodules, carries the release tags (`5.<sequential>.<fix>`), and publishes the image files on its [releases](https://github.com/Openvario/OpenVario/releases) page.                          |
| [meta-openvario](https://github.com/Openvario/meta-openvario)       | The OpenEmbedded layer: distro configuration (`ovlinux`), machine definitions, kernel configuration, and all image recipes — including the OV menu, `fw-upgrade.sh`, and the daemons below. Its issue tracker covers the image. Default branch: `scarthgap`. |
| [ovbuild-container](https://github.com/Openvario/ovbuild-container) | The Docker container the build runs in (see [building a software image](build-image.md)).                                                                                                                                                                    |

## Daemons and tools on the image

| Repository                                      | Role                                                                            |
| ----------------------------------------------- | ------------------------------------------------------------------------------- |
| [sensord](https://github.com/Openvario/sensord) | Daemon polling air data (pressure, temperature) from the OpenVario sensorboard. |
| [variod](https://github.com/Openvario/variod)   | Daemon for the autonomous e-vario; consumes the sensor data.                    |
| [caltool](https://github.com/Openvario/caltool) | Sensor calibration tool.                                                        |

The flight software (XCSoar, OpenSoar) is built from its upstream
repositories and packaged by meta-openvario; the project does not carry a
fork.

## Hardware variants

| Repository                                                        | Role                                          |
| ----------------------------------------------------------------- | --------------------------------------------- |
| [OpenVario-CM4](https://github.com/Openvario/OpenVario-CM4)       | Work for the Raspberry Pi CM4-based hardware. |
| [ovlinux-manifest](https://github.com/Openvario/ovlinux-manifest) | Manifest file for openvario-linux.            |

## Web presence

| Repository                                                  | Role                                                                                         |
| ----------------------------------------------------------- | -------------------------------------------------------------------------------------------- |
| [website](https://github.com/Openvario/website)             | [openvario.de](https://openvario.de/) — static pages built by `build.py`, deployed over FTP. |
| [documentation](https://github.com/Openvario/documentation) | This documentation site, deployed to `/documentation/` on the same server.                   |
