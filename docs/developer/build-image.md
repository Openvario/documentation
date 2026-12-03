# Building a software image

The OpenVario software image is built with Yocto/OpenEmbedded inside a Docker
container. The build configuration lives in the
[OpenVario](https://github.com/Openvario/OpenVario) repository; the recipes
live in the [meta-openvario](https://github.com/Openvario/meta-openvario)
layer.

## Prerequisites

- A Linux installation
- [Docker](https://docs.docker.com/install/)

## Fetching the sources

```sh
git clone --recurse-submodules https://github.com/Openvario/OpenVario.git
cd OpenVario
```

The submodules pin the layers used for reproducible stable releases. For
development, use the `scarthgap` branch of meta-openvario; some parts of the
build (especially the testing image) track upstream development branches and
may break at any time.

## Building

Start the containerized build environment:

```sh
docker run -it --rm -v $(pwd):/workdir \
    ghcr.io/openvario/ovbuild-container:latest --workdir=/workdir
```

Inside the container, configure the build (only necessary once after
fetching):

```sh
source openembedded-core/oe-init-build-env .
```

Select the machine and start the build:

```sh
export MACHINE=ov-cb2-ch70
bitbake openvario-image
```

## Machines

| Machine       | Hardware                                       |
| ------------- | ---------------------------------------------- |
| `ov-cb2-am43` | Cubieboard 2 with AM43 display                 |
| `ov-cb2-ch57` | Cubieboard 2 with CH57 display                 |
| `ov-cb2-ch70` | Cubieboard 2 with CH70 display                 |
| `ov-cb2-pq70` | Cubieboard 2 with PQ70 display                 |
| `ov-cb2-*-s`  | Cubieboard 2 with the DS2 adapter board        |
| `ov-cm4-ch57` | Raspberry Pi CM4 with CH57 display (testing)   |
| `ov-cm4-pq70` | Raspberry Pi CM4 with PQ70 display (testing)   |
| `ov-rpi4`     | Raspberry Pi 4 (development only)              |

The compressed image lands in `tmp/deploy/images/<machine>/` as
`OV-<version>-<machine>.img.gz`; see [release rules](release-rules.md) for the
file name scheme.

If the build fails, check out the `scarthgap` branch of meta-openvario and
retry; if it persists, open an
[issue](https://github.com/Openvario/meta-openvario/issues).
