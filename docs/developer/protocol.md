# OpenVario protocol

sensord, variod, and XCSoar communicate over NMEA sentences with the
proprietary `$POV` talker. This page describes the protocol as of version 1.5
of the
[upstream specification](https://github.com/Openvario/sensord/blob/master/OpenVario_Protocol.md).

## Generic format

```text
$POV,<type>,<value>,<type>,<value>,…*<checksum>
```

- The sentence starts with `$POV` and ends with `*` and a two-character
  checksum.
- One sentence can carry several type/value pairs: `$POV,P,+949.30,Q,-24.57*7D`.
- Types are single letters (lowercase letters mark the sensor-frame variants
  of acceleration and rotation).

## Value pairs

| Type | Value                                                                                       | Unit           |
| ---- | ------------------------------------------------------------------------------------------- | -------------- |
| `S`  | true airspeed                                                                               | km/h           |
| `P`  | static pressure                                                                             | hPa            |
| `Q`  | dynamic pressure                                                                            | Pa             |
| `R`  | total pressure                                                                              | hPa            |
| `T`  | temperature                                                                                 | °C             |
| `V`  | battery voltage                                                                             | V              |
| `E`  | total-energy vario                                                                          | m/s            |
| `e`  | non-compensated vario                                                                       | m/s            |
| `A`  | acceleration, X/Y/Z, body frame (X forward, Y right, Z down)                                | m/s²           |
| `a`  | acceleration, X/Y/Z, sensor frame (axes not parallel to the aircraft)                       | m/s²           |
| `L`  | G load                                                                                      | multiples of g |
| `G`  | angular rate, X/Y/Z, body frame (roll left wing up, pitch nose up, yaw right turn positive) | °/s            |
| `g`  | angular rate, sensor frame                                                                  | °/s            |

Examples: `$POV,S,123.45*05`, `$POV,E,2.15*14`, `$POV,A,-1.5099,-.0292,13.7134*18`.

## Commands

XCSoar sends configuration to the vario with the `C` type:

| Command                  | Meaning                                                                      |
| ------------------------ | ---------------------------------------------------------------------------- |
| `C,VU` / `C,VD` / `C,VM` | vario volume up / down by 10% / mute                                         |
| `C,MC,<value>`           | set McCready setting (e.g. `$POV,C,MC,+0.5*28`)                              |
| `C,WL,<value>`           | wing load from water ballast, relative to the reference weight (1.0 = empty) |
| `C,BU,<value>`           | bugs, relative (1.0 = clean)                                                 |
| `C,RPO,<a>,<b>,<c>`      | real polar coefficients (including bugs and ballast)                         |
| `C,IPO,<a>,<b>,<c>`      | ideal polar coefficients                                                     |

## Checksum

The checksum is the XOR of all bytes between `$` and `*`, as two hexadecimal
characters.

## Transport

sensord serves the sentences on TCP port 4353 on the device; XCSoar connects
to it as the "OpenVario" device ([daemons](daemons.md)). Sentences end with a
terminating `\0`.
