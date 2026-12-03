# Release rules

The image file name and the version scheme are not cosmetic: the on-device
upgrade menu and the release tooling parse them.

## Image file name

```text
OV-<version>-<CPU>-<display>.img.gz
   │        │     │
   │        │     └── SHORT_OV_MACHINE, e.g. CB2-CH57, CB2-CH70, CM4-PQ70
   │        └──────── the git tag of the OpenVario build repository
   └───────────────── static prefix
```

Example: `OV-5.1.0-CB2-CH57.img.gz`. The name is constructed by
[`ovlinux.conf`](https://github.com/Openvario/meta-openvario/blob/scarthgap/conf/distro/ovlinux.conf)
(`IMAGE_NAME = "OV-${IMAGE_VERSION_SUFFIX}-${SHORT_OV_MACHINE}${IMAGE_TYPE}"`);
testing images carry a `testing` marker.

## Version scheme

The version is the git tag of the
[OpenVario](https://github.com/Openvario/OpenVario) build repository and
follows `5.<sequential>.<fix>`, agreed in
[meta-openvario#442](https://github.com/Openvario/meta-openvario/issues/442):

- `5` — major version, tied to the Yocto release (scarthgap)
- sequential — the major image version
- fix — bugfix level

**No dashes inside the tag.** `fw-upgrade.sh` on the device splits the file
name on dashes and extracts the version behind the second dash; a tag like
`5.0.9-1-PRE1` breaks that parse (use `5.0.9_PRE1` if a pre-release marker is
needed).

## Upgrade menu expectations

`fw-upgrade.sh` (Firmware Upgrade in the OV menu) and the recovery menu scan
`openvario/images/` on the USB stick for `O*V*-*.gz` files and compare
versions to refuse downgrades. Keep the file name pattern intact when
publishing or renaming images.

## Release notes

Firmware release notes are generated from the tag history by
[`tools/rel_notes_gen`](https://github.com/Openvario/documentation/tree/master/tools/rel_notes_gen)
and built as PDF in `legacy/release_notes/`.
