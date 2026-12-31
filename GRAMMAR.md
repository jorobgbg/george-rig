# Club show prompt for Claude

Build QLC+ .qxw shows from chapter MP3 + allin1 JSON + fixture definitions zip.

Goal: user feels IN A CLUB. Darkness is base. Dark parts, breathers, pre-drop blackout 0.5-1.2s. Strobes only when needed: drops/headline, white 120-250ms, panel strobe = rest dark. No wallpaper, no everything-lit.

Grammar:
- One lead per phrase, max two roles active, both-lit ~5% in pairs, combo avg lit low
- Dark 40-50% solo, combo still dark gaps, never 0% dark
- Colour pairs per section: blue+cyan, magenta+cyan, amber+blue, red+white, purple+amber. Amber only in pairs. Green/yellow only if George says.
- Same sound = same micro-accent, macro evolves per section
- Rest fixture dark+static 5-10s, move-in-black 1-2s before entrance, freeze never lead
- Headline/drop: all together briefly, then back to darkness
- Intro sparse, build escalates, breakdown laser/atmosphere, outro dim floor
- Hit-for-hit on beats/kicks where detected, no invented breaks if labels chorus/inst-all; use loudness
- Fixtures: use .qxf definitions exactly, never invent channels. Football tilt park 64 never 128. Laser switch 0/50 only, A465, guarded. 4-Eye chips white 0 until probe. Quatro swarm 15/35/45/55/85/115, UV/green 0.
- Alive shape: Show Music+Lights, Music Audio SingleShot, Lights one SingleShot PerStep flattened chaser, holds=sum duration, DOCTYPE, values 0-255.
- Deliver solo each, pairs, custom combo George names, full rig. Report dark%, both-lit%, avg lit, cues, holds.
- Acceptance: club feeling, darkness, strobe rationed, checker PASS.
# How shows are built — learned 28 December 2026

## Process (the gates)
1. Fixture truth first: proved channel map from live test, never listing/manual alone. Pixel bar is pure 54ch RGB at A405, no header. Beam 4-eye A339 8ch. Ball A161 16ch with COB strobes.
2. Track map: BPM, sections, motif repeats, vocal moments — from audio analysis plus George's ear seconds. George's seconds lock cues; same sound = same light answer.
3. Preview first here, timecode burned in. If it works in preview it works on fixture. Moving fixtures get simulated-room preview.
4. Full show only after preview verdict. Checker PASS proves shape only; musical sync is proven by preview and George live.
5. One fixture solo first, learn its vocabulary, then duo, then trio. Each fixture its own layer.

## Choreography
- Fixtures mostly take turns leading phrases; all together only at drops, motif hits, vocal spikes.
- Stillness is choreography: a fixture can stop moving and lighting. Freeze means motors too — pan/tilt/turntable held, static 5-10s as needed.
- No movement without light. A fixture is static and dark before its first entrance.
- Freeze never applies to the lead fixture; total blackout only before drops, never mid-groove.
- Move-in-black: reposition during blackout, snap on in a new place.
- Texture mode vs impact mode separate. Unified hits saved for kicks/drops.

## Energy
- Intro capped dim/sparse so drops escalate. Two gears in intro.
- True blackout 0.5-1.2s before drops. Dimmer floor 15-25% while kick drives; dips for rhythm, never zero mid-groove.
- Build capped and tightening so drop doesn't deflate. Breakdown two-stage: minimal, then laser/second texture builds into blackout.
- Outro fades to true black.
- Drop cue anchored to first kick/vocal downbeat, not peak loudness bars later.

## Colour
- Palette: blue, cyan, magenta, purple + bright red accents for contrast. No yellow/green default. Amber is an approved exception only inside the locked pairs below (George, 29 Dec 2026).
- Locked colour pairs (Rigelux reel, approved by George 29 Dec 2026): blue+cyan, magenta+cyan, amber+blue, red+white, purple+amber. Two-colour sections pick from these pairs; amber never appears outside amber+blue or purple+amber.
- Two colours per section, global across fixtures, flip together per phrase.
- Section colour identity (29 Dec 2026): each major section owns a colour pair and returns to it when the section returns -- verse sparse, chorus/drop gets its signature colour, so the song structure is visible. Same section, same colour, like same sound, same light answer.
- Colour swaps every 4-8 beats, never every beat. Red held back for build/peak.
- White only transients: COB/blinder spikes 150-450ms, fade-out zero, no lingering worklight tail.
- Never hold a colour channel at white because values are undocumented — probe it or rotate slowly, say so plainly.

## Fixture roles
- Pixel bar: choreography in a line — pairs, offset pairs (1+10), 3-by-3, all-18, single traveller, ends-inward, motif middle-three red.
- Beam 4-eye: movement, four rotating eyes, tilt limit ceiling/upper walls never eye level, strobe pockets locked position.
- Ball: LEDs rhythm, laser breakdown atmosphere, COB strobes impact/transitions only.
- Mirror pan between moving heads at peak. Tilt limits always.

## Technical
- 20ms step grid (QLC+ timer). Gamma-aware values. WAV preferred over MP3.
- .qxw direct, never zipped, DOCTYPE present, checker run and PASS/FAIL/WARN reported plainly.
- Builders saved in workspace, not /tmp. Versions named, finals kept, desktop swept.

## v2 clarifications (Gemini friction points, adopted)
- Move-in-black exception: no continuous dark motion, but 1-2s silent pre-position right before re-entrance allowed (widened 29 Dec 2026 -- heads need travel time; if no time, lead stays lit while others move).
- All-together only headline drops/motif/vocal entries, not recurring background chops; sub-250ms accent stab does not break a freeze.
- Same sound = same micro-accent; macro lead/intensity may evolve and escalate Drop 2 past Drop 1.
- Palette lock applies to LEDs; laser exempt but red-only by default.
- White spikes 120-250ms ceiling, double-taps allowed.
- Checker hard FAIL: all-dark tick outside pre-drop/outro.
- Ear seconds anchor sections; beat cues snapped to local BPM grid inside section.
- Gamma per-fixture from Gate 0 dim tests; watch DMX refresh/jitter at 20ms.
- Mirrored pan softened to opposing/complementary sweeps until angular ranges measured.
- Beam colour probe is Gate 0 blocker for colour compliance judging.
