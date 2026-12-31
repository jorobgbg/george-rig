# Master rig patch — George, 29 Dec 2026 (from live notes, verify before rebuilding)

| Fixture | Address | Channels | Notes |
|---|---|---|---|
| Lixada wash | A1 | 14 | excluded from main strobe/wash |
| Quatro FX HQLE10036 | A17 | 13 | swarm bands: 15 red, 35 blue, 45 white, 55 amber, 85 red+blue, 95 green+blue, 115 blue+amber |
| Spot 1 | A33 | 16 | |
| Spot 2 | A49 | 16 | |
| Panel | A65 | 16 | panel strobe = rest dark |
| Spot 3 | A81 | 16 | |
| Spot 4 | A97 | 16 | |
| Bee-Eye | A113 | 16 | |
| Spider L | A129 | 15 | |
| Spider R | A145 | 15 | |
| Football ball | A161 | 16 | LEDs rhythm, laser atmosphere, COB impact. Tilt park 64, NEVER 128 (infinite spin). Ceiling-only tilt |
| Dual head (Tecshow ET) | A177 | 21 | |
| COB L / R (dead, removed) | A219 / A226 | 7 | dark spare, zero only |
| Beam bar | A269 | 38 | |
| 4-eye beam | A339 | 8 | colour chips undocumented, probe outstanding. NOT Fractal |
| Six arm kaleidoscope ZQ02623 | A351 | 24 | |
| Alien laser F6A | A465 | 34 | DECIDED 29 Dec. Currently physically A001 — re-address on unit before any DMX. Switch 50 on, 0 off, NEVER 255 |
| Alien pixel bar 18 | A405 | 54 used | pure RGB 18x3, live-proved. Declared 108 in files. 54CH definition Alien-18x3W-Pixel-Bar-54CH.qxf |

Rules: no invented addresses/maps; clamp values 0-255 after quantization; checker lit masks per fixture; darkness measured; one lead per phrase; both-at-once rationed ~5%; mood/palette journey/breathers.
