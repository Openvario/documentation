# Settings and persistence

A firmware update replaces the entire rootfs. Everything a user or a
service changes must survive it, so it is stored on the data partition
(see [system layout](system-layout.md)). Two mechanisms move state
between the data partition and the running system:

- **Per-daemon persistence** copies whole configuration directories into
  the running system at boot.
- **Settings sync** keeps named settings files on the data partition in
  sync with the system state while it runs.

All paths come from `/usr/libexec/openvario/paths.sh`, so scripts can be
relocated or tested by overriding `OV_PATHS` and the `*_FILE` variables.

## Daemon persistence

`recipes-apps/ov-persistence/` packages a template service
(`ov-persistence@.service`) plus one script per daemon. At boot,
`ov-persistence@connman`, `ov-persistence@sensord`, and so on copy the
daemon's state from `.../OpenVario/system/<daemon>` back into `/etc`
before the daemon starts. Each script restores:

| Script                    | Restores                                          |
| ------------------------- | ------------------------------------------------- |
| `persistence-connman`     | Wi-Fi networks and passwords (`/var/lib/connman`) |
| `persistence-dropbear`    | SSH host keys                                     |
| `persistence-sensord`     | `/etc/sensord.conf`                               |
| `persistence-variod`      | `/etc/variod.conf`                                |
| `persistence-touchscreen` | Touch calibration (`pointercal`, libinput rule)   |

A matching set of `*.conf` files tells each daemon where its persistent
copy is stored.

## Settings

Pilot-visible settings are individual files under
`.../OpenVario/settings/`:

```text
settings/
├── display/
│   ├── brightness
│   └── rotation
├── application/main_app      # xcsoar or opensoar
└── services/                 # one file per service: active or inactive
```

`recipes-apps/ov-system-settings-sync/` keeps these files and the
running system consistent, in both directions:

- **At boot**, `restore-display-config.service` and
  `restore-service-policy.service` apply the stored settings: brightness
  and rotation are written to the display, and `service-policy.sh`
  creates or removes the systemd enablement links for
  `dropbear.socket`, `sensord.service`, and `variod.service`.
- **While running**, `sync-display-config.service` (triggered by a path
  unit and a timer) and `sync-service-policy.service` (triggered by a
  path unit) write changes on the device back into the settings files.
  Writes go through a lock file and atomic rename, so a power cut cannot
  leave a half-written setting.

## config.uEnv

The boot configuration `/boot/config.uEnv` on the first partition is
regenerated from the settings by `boot-config.sh`. It carries three keys
that must be known before the rootfs is mounted or by the upgrade
tooling: `brightness`, `rotation`, and `main_app`.

- `main-app-config.sh` is the command-line interface the OV menu uses:
  `main-app-config.sh set xcsoar` stores the selection in
  `settings/application/main_app` and projects it into `config.uEnv`;
  `restore` does the reverse at boot.
- `fw-upgrade.sh` reads `config.uEnv` to identify the installed image
  (`image-version-info`) and to restore settings after an upgrade.

Because the file is on the boot partition, it is read before the data
partition is mounted.

## Testing the scripts

The shell scripts above are tested without a device.
`tests/system-tools/` in meta-openvario runs them against mock
commands:

```sh
git clone https://github.com/Openvario/meta-openvario.git
cd meta-openvario
bash tests/system-tools/run.sh
```

The runner points `OV_PATHS` at the in-tree `paths.sh`, puts mock
`systemctl`, `udevadm`, `ts_calibrate`, and others at the front of
`PATH`, and uses temporary directories as `DATA_DIR`. It covers the
settings-common helpers, system info, persistence, legacy restore, and a
boot-projection race test. No root and no hardware are required, so the
tests run on any checkout of meta-openvario.
