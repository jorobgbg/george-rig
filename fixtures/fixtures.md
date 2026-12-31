# George's DMX rig — from Freestyler X2 screenshots, 14 Dec 2026

Control: Freestyler X2 (Windows), hardware console, USB-to-DMX interface owned.
Babylon LightShow: early access registered 14 Dec 2026 (gkrastev@gmail.com, role DJ; one month free + 50% off at launch).

| # | Fixture | DMX address | Channels |
|---|---------|-------------|----------|
| 1 | Mini Moving Head 10W-1 | 1–13 | 13 |
| 2 | Mini Moving Head 10W-2 | 17–29 | 13 |
| 3 | Mini Moving Head 10W-3 | 33–45 | 13 |
| 4 | Mini Moving Head 10W-4 | 49–61 | 13 |
| 5 | Mini LED Moving Head 7x12W-5 (wash) | 65–78 | 14 |
| 6 | ZQ02014-6 (moving head) | 81–96 | 16 |
| 7 | Mini LED Gobo Spot 11ch-7 (Fractal Mini) | 97–107 | 11 |
| 8 | ET-8 (dual-head) | 113–125 | 13 |
| 9 | Moving Ball-9 | 129–146 | 18 |
| 10 | LED Mini Spider-10 | 149–163 | 15 |

10 fixtures, 139 channels used of 512, gaps left between fixtures.
Fixture profile folders in Freestyler: _SHEHDS, AMERICAN DJ, BARA, CHINA, FRACTAL, FUN GENERATION, GENERIC, IBIZA LIGHT, PINSPOT, SHEDS, TECSHOW, UKING, UNKNOWN.
Still unknown: exact brand/model per fixture, per-channel functions (need channel maps from Freestyler fixture files or manuals), physical positions in room.

## Channel maps (from George's .fxt files, 14 Dec 2026; copies in freestyler-fixtures/)

- Mini Moving Head 10W (13ch, x4): 1 Pan, 2 Pan fine, 3 Tilt, 4 Tilt fine, 5 (blank/macro), 6 Dimmer, 7 Strobe, 8 Red, 9 Green, 10 Blue, 11 Amber, 12 (blank), 13 Reset. Generic Chinese.
- Mini LED Moving Head 7x12W wash (14ch): 1 Pan, 2 Pan fine, 3 Tilt, 4 Tilt fine, 5 Motor Speed, 6 Dimmer, 7 Strobe, 8 Color Jump, 9 Color Jump Speed, 10 R, 11 G, 12 B, 13 White, 14 Reset. Pan 540 / tilt 180 in profile.
- ZQ02014 U'King (16ch): 1 Pan, 2 Pan fine, 3 Tilt, 4 Tilt fine, 5 Speed XY, 6 Dimmer, 7 Strobe, 8 R, 9 G, 10 B, 11 WW, 12 Prism, 13 Laser, 14 Auto, 15 Auto Speed, 16 Reset.
- Fractal Mini LED Gobo Spot (11ch): 1 Pan, 2 Pan fine, 3 Tilt, 4 Tilt fine, 5 Color wheel (white/red/yellow/blue/green/orange/pink/cyan/rainbow), 6 Gobo wheel (7 gobos + scroll), 7 Strobe, 8 Dimmer, 9 PT Speed, 10 Auto/Sound, 11 Reset.
- ET Tecshow dual-head (13ch): 1 Pan, 2 X Rot, 3 Y1, 4 Y2, 5 Speed, 6 Strobe, 7 Dimmer, 8 R, 9 G, 10 B, 11 WW, 12 Halo, 13 Reset.
- Moving Ball Sheds (18ch): 1 Pan, 2 Pan fine, 3 Tilt, 4 Tilt fine, 5 PT Speed, 6 Dimmer, 7 Strobe, 8 Color1, 9 Green, 10 Blue, 11 Amber, 12 Red Laser, 13 Green Laser, 14 Laser Strobe, 15 Programs, 16 Prog Auto, 17 Auto Speed, 18 Reset.
- LED Mini Spider U'King (15ch): 1 Motor 1, 2 Motor 2, 3 Dimmer, 4 Strobe, 5-8 RGBW bar 1, 9-12 RGBW bar 2, 13 Prog, 14 Speed, 15 Reset.

Extra profiles sent but NOT in current patch: Bara LED Beam 8x8, BarBEAM 8x12, China single-head RGB scanning, FunGeneration RGBWW, Ibiza MHBEAM60FX, Moving Head LED Spot 30W, PinSpot, Tecshow Thunderstorm, magic_ball. Possibly other fixtures owned/not patched — ask George.
George 14 Dec 2026: he owns the extra-profile fixtures too, he thinks — not currently patched. Quantities/condition unknown.
QLC+ 4.14.4 installed 14 Dec 2026. Patch in QLC (sequential, fixtures to be set to match): ET 1, Ball 14, Gobo 32, Spider 43, ZQ 58, Wash 74, heads 88/101/114/127. Hardware controller is his main control; Freestyler past. First show generated: Metodi Hristov Alive, 12 scenes + timed chaser in shows/alive-metodi-hristov.qxw (untested live, USB output not yet selected).
George 14 Dec late: QLC Alive show test postponed to 15 Dec daytime. Steps given: set fixture addresses to QLC patch, chain+power, close Freestyler, open qxw, Inputs/Outputs Universe1 USB output, Simple Desk ch7-10 ET sanity check, Functions play chaser + track together.
Interface found 14 Dec night: USB-RDM-DMX dongle with Bluetooth marking + QR (photo). Similar units reported Android-app (RY Ai) controlled, may NOT work as PC/QLC interface — tomorrow's test decides: plug into PC, check QLC Inputs/Outputs list. If invisible, options: proper Enttec/OpenDMX-type interface (~€20-40) or app route.
Tested 15 Dec 00:00: USB-RDM-DMX Bluetooth dongle plugged in, QLC restarted, DMX USB still None — app-only, not a PC interface. George has another interface somewhere, not found yet. Next: hunt it 15 Dec daytime or order Enttec/OpenDMX-type PC interface.
15 Dec 00:27 SUCCESS: second interface is generic uDMX cable (USB 16C0:05DC, used with Freestyler). QLC uDMX plugin showed None with libusb0 driver; Zadig replaced with WinUSB, PC restart, QLC now lists "1: uDMX". Next: tick Output Universe 1 in show file, set fixture addresses, chain, test Alive. Bluetooth USB-RDM-DMX dongle is app-only, not PC. No interface purchase needed.
15 Dec ~00:39 ET proof-of-concept WORKED live: ET alone at address 1, Alive ET-only show ran (v3 dynamic). George feedback: more dynamic, dark moments, strobes, rays; unused fixture options; dip at 0:53-0:55 read as stopped (blackout too long); wants sometimes one head, sometimes other, sometimes rings only. That needs ET 21-channel mode (independent heads/rings). v4 built: shows/alive-et-21ch-v4.qxw + updated shows/Tecshow-ET.qxf (replace in %USERPROFILE%\QLC+\Fixtures, restart QLC+, tick uDMX Output per-file). George set ET to 21ch mode ~00:48; v4 live result not yet reported. Note: WinUSB swap may stop Freestyler seeing uDMX (Zadig can switch back).
ET identified: same fixture as Ibiza Light MHBEAM60-FX dual wash/beam, manual saved dmx-rig/ET-MHBEAM60FX-manual.pdf. 13CH: 1 Pan,2 Pan Endless,3 Tilt1,4 Tilt2,5 Speed(0 fast-255 slow),6 Strobe(0 open),7 Dimmer,8R9G10B11W,12 Halo Effect,13 Auto. 21CH: 1 Pan,2 PanFine,3 Endless,4 Tilt1,5 T1Fine,6 Tilt2,7 T2Fine,8 Speed,9 Strobe,10 Dimmer,11-14 LED1 RGBW,15-18 LED2 RGBW,19 Halo1,20 Halo2,21 Auto. Endless:0-15 none,16-125 CW fast-slow,125-145 stop,146-255 CCW slow-fast. Halo ranges:0-5 closed,6-131 segment colours,132-179 full,180-217 gradual,218-255 jump. Auto:28-82 sound,113-168 auto run,200-239 reset. v4 test: rings only, dimmer found on ch7 => fixture still in 13CH, Chnd 21CH needs ENTER confirm. v5 to rebuild with speed 0=fast.
ET v7 PARTY (alive-et-v7-party.qxw) live-approved by George night 14-15 Dec: "thats much better". Party grammar: single-head alternation every beat, strobe in hits, white burst/8 beats, blackout punches, rings jump. One-play Show (music+lights) works. USB disconnect suspicion unresolved but v7 ran better.

## ZQ02623 Kaleidoscope six-arm (added 15 Dec 2026)
- UKing ZQ02623, six beam arms + central kaleidoscope ball + red/green lasers + white/gold strobe. 24 channels, manual saved ZQ02623-manual.pdf.
- Map: 1 X axis, 2 X speed (0 fast), 3 kaleido rotate (0 off, 1-255 fwd/rev slow-fast), 4-9 beam 1-6 tilt, 10 dimmer, 11 strobe, 12-15 kaleido RGBW, 16-19 beam RGBW, 20 red laser, 21 green laser, 22 white flash, 23 gold flash, 24 macro (0-50 off, 51-150 random, 151-250 sound, 251-255 reset).
- Duo show alive-duo-et-zq02623.qxw: ET addr 1 (21ch), ZQ02623 addr 22. Definition UKing-ZQ02623-Kaleidoscope.qxf.
- Duo v2 call/response (15 Dec, George direction): fixtures complement, not all on. ET solo / wheel solo / strobe solo / laser accents / rings only / breakdown wheel only; everything together only at DROP. File alive-duo-v2-call-response.qxw.

## Hybrid plan, 15 Dec 2026 afternoon
George: teach QLC+ in lessons while building; practise now even if uDMX drops; headphones when dancing (neighbours), so audio triggers need Stereo Mix. QLC+ chain: ET 1, ZQ02623 22, ceiling spots x4 (10W, ceiling-fixed) 46/59/72/85, spiders x2 (ceiling-fixed) 98/113. Controller chain (separate): laser, smoke machine (owned, tiny bursts), strobe panel. Manuals still to find: laser, strobe panel, smoke. Practice file shows/practice-ceiling-spots-spiders-v1.qxw + qlc-hybrid-rig-plan-15-dec.md.

## Hardware controller (15 Dec 2026)
- Lotronic LC192DMX-MINI 192-channel mini DMX controller. Manual saved LC192DMX-MINI-controller-manual.pdf.
- 12 fixtures x 16 channels, fixture buttons spaced 16: addresses 1,17,33,49,65,81,97,113,129,145,161,177.
- 30 banks x 8 scenes = 240 scenes, 6 chases, music/auto/tap, blackout, 8 faders page A 1-8 B 9-16, MIDI in.
- Hybrid plan: QLC+ chain programmed (ET,ZQ,spots,spiders), controller chain hands-on (laser,smoke,strobe panel). Controller fixtures must use 16-spaced addresses.
- George dances headphones to avoid neighbours; QLC audio triggers need Stereo Mix not mic.
- Smoke machine owned, small room tiny bursts.
- Spiders + 4 small spots ceiling-fixed.

## Quatro FX HQLE10036 (manual received 15 Dec 2026)
- HQPower Quatro FX: wash RGB+UV, swarm effect, red/green laser, SMD strobe, rotating motor.
- 4CH mode: 1 wash colour/rainbow, 2 SMD strobe, 3 motor CW/CCW, 4 laser motor.
- 13CH mode: 1 R,2 G,3 B,4 UV,5 wash macro,6 wash strobe,7 swarm macro,8 swarm strobe,9 motor,10 laser R/G/rainbow,11 laser motor,12 SMD strobe,13 auto/sound programme.
- Manual saved Quatro-FX-HQLE10036-manual.pdf. Good controller-chain fixture (simple macros) or QLC breakdown laser.

## Football Beam & Laser moving head (manual 15 Dec 2026)
- Ceiling centre of room. 55W RGBW + red/green laser + flash, pan 540 tilt 360/infinite rotate.
- 16/18CH modes; map in Football-Beam-Laser.qxf (18CH preferred). Manual Football-Beam-Laser-manual.pdf.
- Centrepiece fixture: QLC+ chain, breakdown laser solo, drop RGBW+laser+flash.

## Stage Right Party Mini-Spider (manual 15 Dec 2026) — CORRECTION
- 8x3W RGBW, 7/15CH. 15CH: 1 Motor1,2 Motor2,3 Master dimmer,4 Strobe,5-12 LED1-8 individual dimming,13 Effect 1-24 (Effect 25 sound-activated exists only in 7CH mode),14 Effect speed fast-to-slow,15 Reset 241-255.
- This differs from Freestyler UKing spider profile (RGBW bar1/bar2). Verify which spiders George owns before trusting practice file colours; motor/dimmer/strobe channels agree.
- Definition built 15 Dec 2026 from that manual: shows/StageRight-Party-Mini-Spider.qxf (15CH + 7CH, XML validated). Use only if ceiling spiders are Stage Right; if UKing, Freestyler RGBW-bar map stands.

## Moving Head Beam 16CH (manual photos 15 Dec 2026)
- Bee-eye style 6 LEDs + centre, green laser. 1 Pan,2 PanFine,3 Tilt,4 TiltFine,5 XY speed fast-slow,6 Dimmer,7 Strobe,8 R,9 G,10 B,11 W,12 rotary motor,13 green laser,14 macro (0-29 manual),15 auto speed,16 reset.
- Definition Moving-Head-Beam-16CH.qxf. Keep macro ch14 at 0 in shows.

## SHEHDS 30W COB RGB x2 (manual photos 15 Dec 2026)
- 7CH: 1 Dimmer,2 R,3 G,4 B,5 Strobe,6 Macro (0-50 manual),7 Macro speed. Definition SHEHDS-30W-COB-RGB.qxf.
- Pair: wall wash / uplight, QLC or controller. Keep macro 0.

## Moving Head 4-Eye 8CH (manual photos 15 Dec 2026)
- 1 Pan,2 Tilt,3 XY speed,4 Dimmer,5 Strobe,6 Colour chips (0-9 white,10-144 colours,145+ rotation),7 Turntable,8 Macro (0-50 manual). Definition Moving-Head-4Eye-8CH.qxf.

## SHEHDS beam bar 8x12W RGBW (manual photos 15 Dec 2026; full manual found online same day)
- 38CH: 1 Horizontal, 2 Horizontal speed, 3 Built-in effect (0-10 none, 11-250 effects 1-22, 251-255 voice), 4 Effect speed, 5 Total dimming, 6 Strobe, 7-38 BAR1-8 RGBW each (BAR1 7-10 ... BAR8 35-38). Keep ch3 at 0-10 for manual per-bar control.
- 9CH: 1 Horizontal, 2 Speed, 3 Built-in effect, 4 Effect speed, 5 Total dimming, 6 R, 7 G, 8 B, 9 W (no strobe channel in 9CH).
- Definition built 15 Dec 2026: shows/SHEHDS-Beam-Bar-8x12W.qxf (38CH + 9CH, XML validated). Online manual start matches George's photos.

## 432 LED strobe panel 7CH — MAPPED LIVE 15 Dec 2026
- George mapped on hardware controller: 1 Dimmer,2 Red,3 Green,4 Blue,5 Strobe slow-fast,6 Effect mode (manual low, ~47 animated pattern, 52+ colour cycle),7 Figure select (needs 6 on; rainbows, shapes, arrows, hearts in video sweep).
- Definition Strobe-Panel-432-7CH.qxf. Manual still lost, no longer needed.
- Trio show alive-trio-v1-et-zq-panel.qxw: ET1 ZQ22 panel46, panel joins call/response, white strobe sustained/drop, figures breakdown/outro.
- George rule 15 Dec 2026: dark THEN strobe, not all at same time. v2 alive-trio-v2-dark-then-strobe.qxw: 180ms blackout inserted before every panel-strobe entry (50 added, stolen from preceding step, total timing unchanged 280382ms), ZQ strobe/lasers zeroed in panel-strobe scenes so panel is truly solo. Untested live; FTDI cable due 18 Dec.
- 15 Dec: Shook Ones rewritten from zero, MP3 not opus (QLC+ may not play opus). Custom skill dmx-light-show-designer saved. Continue when FTDI cable arrives 18 Dec.
