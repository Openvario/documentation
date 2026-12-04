# Sensord and variod

Two daemons turn the sensorboard into a vario and feed XCSoar. Both are
packaged by meta-openvario (`recipes-apps/sensord/`, `recipes-apps/variod/`)
and start automatically on boot.

```text
sensorboard (I²C)
   │
   ▼
sensord ──► $POV sentences ──► XCSoar (TCP 127.0.0.1:4353)
   │
   ▼
variod ──► e-vario audio
```

## sensord

[sensord](https://github.com/Openvario/sensord) polls the sensorboard over
I²C: barometric pressure sensors, the differential pressure sensor for
airspeed, temperature, and the supply voltage (via the ADS1110/ADS1100 ADC).
It applies the per-sensor calibration, filters the pressure signal, computes
the total-energy vario, and publishes the values as NMEA `$POV` sentences
([protocol](protocol.md)).

- Calibration and behavior come from `/etc/sensord.conf`: per-sensor offset,
  linearity, and I²C address/bus, the glitch filter, the voltage divider
  factor, and which sentences are emitted (`output_POV_E`, `output_POV_P_Q`,
  `output_POV_T`, …).
- XCSoar connects as the "OpenVario" device on port 4353 and sends commands
  back over the same channel (volume, McCready, ballast, bugs, polar).

## variod

[variod](https://github.com/Openvario/variod) is the autonomous e-vario. It
consumes the `$POV` sentences, computes the audio from the climb rate or from
the speed-to-fly value, and drives the vario speaker.

- The audio character comes from `/etc/variod.conf`: deadband, base frequency
  and frequency gain for positive and negative climb, pulse shape, and a
  separate `stf_*` section for speed-to-fly audio.
- A [testbench](https://github.com/Openvario/variod/tree/master/testbench)
  can replay recorded NMEA flights (`sensordsim`) for tuning without hardware.

Pilot-facing behavior (volume, audio modes, the OV menu) is in the
[user guide](../user-guide/audio-vario.md).
