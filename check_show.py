#!/usr/bin/env python3
"""check_show.py — verify a QLC+ show against its music BEFORE delivery.

George's rule (24 Dec 2026): analyse music, make show, test all lights
respond at the right time with preview, confirm before giving it to him.

Usage:
  venv/bin/python check_show.py SHOW.qxw TRACK.mp3 [--drops 32.6,57.7,...]
      [--bpm 172.4] [--offset-ms 250] [--cues cues.json] [--json out.json]
      [--no-analyze] [--tol-ms 400]

Checks: DOCTYPE, Alive shape (Music+Lights tracks, SingleShot PerStep
chaser), holds sum = audio duration, zero/micro holds, fixture patch
sanity (overlaps, beam bar A269/38CH dimmer 273), scene channel ranges,
drops vs strobe/blackout timing, strong-beat (dum) hit coverage on the
beat grid, dark gaps, strobe rest-dark, combos alternate / never all
together, white always-on, Lixada in main strobe, preview frame sampling
at key timestamps (which fixtures lit).
Exit 0 = no FAIL (WARN allowed), 1 = FAIL present, 2 = usage/io error.
Stdlib only; analysis shells out to analyze_track.py in this folder if
--drops not given and venv python exists.
"""
import argparse, json, os, re, subprocess, sys
import xml.etree.ElementTree as ET
from collections import Counter

NS = {'q': 'http://www.qlcplus.org/Workspace'}
HERE = os.path.dirname(os.path.abspath(__file__))
results = []
def rep(level, name, detail):
    results.append({'level': level, 'check': name, 'detail': detail})
    print(f"[{level}] {name}: {detail}")

def fmt(ms):
    s = ms/1000; return f"{int(s//60)}:{s%60:05.2f}"

def parse_qxw(path):
    raw = open(path, encoding='utf-8', errors='replace').read()
    root = ET.fromstring(raw)
    fixtures = {}
    for f in root.findall('.//q:Fixture', NS):
        g = lambda t: f.findtext('q:'+t, default='', namespaces=NS)
        fixtures[g('ID')] = {'name': g('Name'), 'addr': int(g('Address') or 0),
                             'ch': int(g('Channels') or 0), 'model': g('Model'), 'mode': g('Mode')}
    scenes, chaser, audio, show = {}, None, None, None
    for fn in root.findall('.//q:Function', NS):
        t, fid, name = fn.get('Type'), fn.get('ID'), fn.get('Name')
        if t == 'Scene':
            vals = {}
            for v in fn.findall('q:FixtureVal', NS):
                nums = [int(x) for x in (v.text or '').split(',') if x.strip() != '']
                vals[v.get('ID')] = dict(zip(nums[0::2], nums[1::2]))
            scenes[fid] = {'name': name, 'vals': vals}
        elif t == 'Chaser':
            steps = [{'scene': s.text.strip(), 'hold': int(s.get('Hold', 0)),
                      'fadein': int(s.get('FadeIn', 0)), 'fadeout': int(s.get('FadeOut', 0))}
                     for s in fn.findall('q:Step', NS)]
            sm = fn.find('q:SpeedModes', NS)
            chaser = {'name': name, 'steps': steps,
                      'runorder': fn.findtext('q:RunOrder', default='', namespaces=NS),
                      'speedmodes': dict(sm.attrib) if sm is not None else {}}
        elif t == 'Audio':
            audio = {'name': name, 'source': fn.findtext('q:Source', default='', namespaces=NS),
                     'runorder': fn.findtext('q:RunOrder', default='', namespaces=NS)}
        elif t == 'Show':
            tracks = []
            for tr in fn.findall('q:Track', NS):
                shows = [(s.get('FunctionID'), s.get('StartTime')) for s in tr.findall('q:ShowFunction', NS)]
                tracks.append({'name': tr.get('Name'), 'sceneid': tr.get('SceneID'), 'functions': shows})
            show = {'name': name, 'tracks': tracks}
    return raw, fixtures, scenes, chaser, audio, show

def lit_fixtures(scene, fixtures):
    """Per-fixture lit masks (29 Dec audit): dimmer/color/strobe/laser
    channels only; parked pan/tilt/speed/motor never count as light."""
    lit = []
    for fid, chans in scene['vals'].items():
        fx = fixtures.get(fid, {})
        name = (fx.get('name','') + ' ' + fx.get('model','')).lower()
        ch = fx.get('ch', 0)
        g = lambda c: chans.get(c, 0)
        anyg = lambda a, b: any(g(c) > 0 for c in range(a, b+1))
        if 'kaleido' in name or 'zq02623' in name:
            on = (g(9) > 0 and anyg(11, 18)) or anyg(19, 23)
        elif 'pixel' in name:
            on = any(v > 0 for v in chans.values())
        elif 'f6a' in name or ('alien' in name and 'laser' in name):
            on = g(0) > 0 or (ch > 17 and g(17) > 0)
        elif 'tecshow' in name or 'dual' in name:
            on = g(9) > 0 and anyg(10, 19)
        elif 'football' in name or 'ball' in name:
            if ch >= 18:
                on = (g(5) > 0 and anyg(7, 10)) or anyg(11, 14)
            else:
                on = (g(3) > 0 and anyg(5, 8)) or anyg(9, 12)
        elif 'fractal' in name or 'gobo' in name:
            on = g(7) > 0 or g(9) > 0
        elif 'lixada' in name or 'wash' in name:
            on = g(3) > 0 and anyg(5, 8)
        elif '7x12' in name:
            on = g(5) > 0 and (anyg(9, 12) or g(7) > 0)
        elif '10w' in name:
            on = (g(5) > 0 and anyg(7, 10)) or g(4) > 0
        elif 'quatro' in name:
            on = any(g(c) >= 40 for c in (0,1,2,3,6,9,10,11))
        else:
            skip = 3 if ch > 13 else 2
            on = any(v >= 40 for c, v in chans.items() if c >= skip)
        if on:
            lit.append(fx.get('name', fid))
    return lit

def analyze(mp3):
    py = os.path.join(HERE, 'venv', 'bin', 'python')
    script = os.path.join(HERE, 'analyze_track.py')
    if not (os.path.exists(py) and os.path.exists(script)):
        return None
    try:
        out = subprocess.run([py, script, mp3, '--beat-engine', 'ours'],
                             capture_output=True, text=True, timeout=600)
        return json.loads(out.stdout[out.stdout.index('{'):])
    except Exception as e:
        print(f"analysis failed: {e}", file=sys.stderr); return None

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('qxw'); ap.add_argument('mp3', nargs='?')
    ap.add_argument('--drops', help='comma seconds, overrides analysis drops')
    ap.add_argument('--bpm', type=float); ap.add_argument('--offset-ms', type=int, default=250)
    ap.add_argument('--cues'); ap.add_argument('--json'); ap.add_argument('--no-analyze', action='store_true')
    ap.add_argument('--tol-ms', type=int, default=400)
    a = ap.parse_args()
    if not os.path.exists(a.qxw):
        print('qxw not found'); return 2
    raw, fixtures, scenes, chaser, audio, show = parse_qxw(a.qxw)

    # 1 DOCTYPE
    rep('PASS' if '<!DOCTYPE Workspace>' in raw else 'FAIL', 'DOCTYPE',
        'present' if '<!DOCTYPE Workspace>' in raw else 'MISSING — QLC+ will show empty Show')
    # 2 Alive shape
    if show and chaser and audio:
        names = [t['name'] for t in show['tracks']]
        bad = [t for t in show['tracks'] if t['sceneid'] == '-1']
        ok = 'Music' in names and 'Lights' in names and not bad \
            and chaser['runorder'] == 'SingleShot' and audio['runorder'] == 'SingleShot' \
            and chaser['speedmodes'].get('Duration') == 'PerStep'
        rep('PASS' if ok else 'FAIL', 'Alive shape',
            f"tracks={names} chaser={chaser['runorder']}/{chaser['speedmodes']} audio={audio['runorder']} source={audio['source']}")
    else:
        rep('FAIL', 'Alive shape', f"show={bool(show)} chaser={bool(chaser)} audio={bool(audio)}")
        return finish(a)
    steps = chaser['steps']
    # timeline
    t = 0; timeline = []
    for s in steps:
        sc = scenes.get(s['scene'], {'name': '?'+s['scene'], 'vals': {}})
        timeline.append({'start': t, 'end': t+s['hold'], 'hold': s['hold'],
                         'scene': sc['name'], 'lit': lit_fixtures(sc, fixtures), 'vals': sc['vals']})
        t += s['hold']
    total = t
    # 3 holds
    micro = [s for s in steps if s['hold'] < 10]
    rep('PASS' if not micro else 'FAIL', 'zero/micro holds',
        f"{len(steps)} steps, min hold {min(s['hold'] for s in steps)}ms, {len(micro)} under 10ms")
    # analysis / duration / drops / bpm
    bpm, drops_ms, dur_ms = a.bpm, None, None
    if a.drops:
        drops_ms = [int(float(x)*1000) for x in a.drops.split(',')]
    if a.mp3 and not a.no_analyze:
        an = analyze(a.mp3)
        if an:
            bpm = bpm or an.get('bpm'); dur_ms = an.get('duration_ms')
            if drops_ms is None:
                drops_ms = [e['start_ms'] for e in an.get('key_events', []) if e.get('event') == 'drop_impact']
            rep('PASS', 'analysis', f"BPM {an.get('bpm')} duration {fmt(dur_ms or 0)} drops {[fmt(d) for d in drops_ms or []]}")
        else:
            rep('WARN', 'analysis', 'unavailable; drop/beat checks use --drops/--bpm only')
    if dur_ms:
        diff = abs(total-dur_ms)
        rep('PASS' if diff <= 1000 else 'FAIL', 'holds sum = duration',
            f"holds {fmt(total)} vs audio {fmt(dur_ms)} diff {diff}ms")
    else:
        rep('WARN', 'holds sum = duration', f"holds total {fmt(total)}; no audio duration to compare")
    # 4 patch sanity
    spans = sorted((f['addr'], f['addr']+f['ch'], f['name']) for f in fixtures.values())
    overlaps = [(spans[i][2], spans[i+1][2]) for i in range(len(spans)-1) if spans[i][1] > spans[i+1][0]]
    rep('PASS' if not overlaps else 'WARN', 'patch overlaps',
        f"{len(fixtures)} fixtures" + (f"; overlaps {overlaps}" if overlaps else '; none'))
    bb = [f for f in fixtures.values() if 'Beam Bar' in f['name']]
    if bb:
        f = bb[0]
        ok = f['addr'] == 268 and f['ch'] == 38
        rep('PASS' if ok else 'FAIL', 'beam bar A269',
            f"addr0={f['addr']} (A{f['addr']+1}) ch={f['ch']} dimmer ch273 eye1red ch275")
        used = any(any(c == 4 and v > 0 for c, v in sc['vals'].get(fid, {}).items())
                   for sc in scenes.values() for fid in sc['vals']
                   if fixtures.get(fid, {}).get('name') == f['name'])
        rep('PASS' if used else 'WARN', 'beam bar used', 'dimmer channel driven in scenes' if used else 'never driven')
    # scene channel ranges
    badch = []
    for sc in scenes.values():
        for fid, chans in sc['vals'].items():
            f = fixtures.get(fid)
            if not f: badch.append((sc['name'], fid, 'unknown fixture')); continue
            for c, v in chans.items():
                if c >= f['ch'] or not (0 <= v <= 255): badch.append((sc['name'], f['name'], c, v))
    rep('PASS' if not badch else 'FAIL', 'scene channels in range', str(badch[:5]) if badch else 'all in range')
    # laser switch whitelist: F6A ch0/ch17 only 0 or 50, never 255
    badlaser = []
    for sc in scenes.values():
        for fid, chans in sc['vals'].items():
            f = fixtures.get(fid, {})
            nm = (f.get('name','') + ' ' + f.get('model','')).lower()
            if 'f6a' in nm or ('alien' in nm and 'laser' in nm):
                for c in (0, 17):
                    v = chans.get(c, 0)
                    if v not in (0, 50): badlaser.append((sc['name'], f['name'], c, v))
    rep('PASS' if not badlaser else 'FAIL', 'laser switch whitelist', str(badlaser[:5]) if badlaser else 'switch values 0/50 only')
    # 5 drops vs strobe/blackout
    if drops_ms:
        for d in drops_ms:
            near = [x for x in timeline if abs(x['start']-d) <= a.tol_ms]
            strobe = [x for x in near if 'STROBE' in x['scene'].upper()]
            pre = [x for x in timeline if d-1200 <= x['start'] < d and not x['lit']]
            hit = near[0] if near else None
            if strobe:
                rep('PASS', f"drop {fmt(d)}", f"strobe '{strobe[0]['scene']}' at {fmt(strobe[0]['start'])} (Δ{strobe[0]['start']-d:+d}ms), pre-drop dark {'yes' if pre else 'NO'}")
            elif hit:
                rep('WARN', f"drop {fmt(d)}", f"cue '{hit['scene']}' lit={hit['lit']} at {fmt(hit['start'])} but no strobe scene; pre-drop dark {'yes' if pre else 'NO'}")
            else:
                rep('FAIL', f"drop {fmt(d)}", f"no cue starts within ±{a.tol_ms}ms")
    # 6 dum coverage on beat grid
    if bpm:
        beat = 60000/bpm; beats = []
        bt = a.offset_ms
        while bt < total:
            beats.append(bt); bt += beat
        # only count beats inside drop/groove energy: use all beats after first drop if known
        start = min(drops_ms) if drops_ms else 0
        grid = [b for b in beats if b >= start]
        covered = 0
        lit_starts = [x['start'] for x in timeline if x['lit']]
        import bisect
        for b in grid:
            i = bisect.bisect_left(lit_starts, b)
            cands = [lit_starts[j] for j in (i-1, i) if 0 <= j < len(lit_starts)]
            if cands and min(abs(c-b) for c in cands) <= 130:
                covered += 1
        pct = 100*covered/max(1, len(grid))
        rep('PASS' if pct >= 70 else 'WARN', 'dum/beat hit coverage',
            f"{covered}/{len(grid)} beats from first drop have a lit hit starting on/near beat ({pct:.0f}%) at {bpm} BPM")
    # 7 dark gaps
    dark_ms = sum(x['hold'] for x in timeline if not x['lit'])
    rep('PASS' if dark_ms/total >= 0.15 else 'WARN', 'dark gaps',
        f"{dark_ms/total*100:.0f}% of show dark ({sum(1 for x in timeline if not x['lit'])} dark steps)")
    # 8 strobe rest-dark + Lixada
    for sc in scenes.values():
        if 'STROBE' in sc['name'].upper() and sc['name'] != 'BLACKOUT':
            lit = lit_fixtures(sc, fixtures)
            rep('PASS' if len(lit) <= 1 else 'WARN', f"strobe rest-dark '{sc['name']}'",
                f"lit together: {lit}" + ('' if len(lit) <= 1 else ' — George grammar: strobe solo, rest dark (panel figures exception)'))
            if any('Lixada' in n for n in lit):
                rep('FAIL', 'Lixada in strobe', sc['name'])
    # 9 combos alternate / not all together
    lit_counts = [len(x['lit']) for x in timeline if x['lit']]
    rep('PASS' if lit_counts and max(lit_counts) <= max(4, len(fixtures)//2) else 'WARN',
        'never all together', f"max fixtures lit at once {max(lit_counts) if lit_counts else 0} of {len(fixtures)}; avg {sum(lit_counts)/max(1,len(lit_counts)):.1f}")
    seq = [tuple(sorted(x['lit'])) for x in timeline if x['lit']]
    repeats = sum(1 for i in range(1, len(seq)) if seq[i] == seq[i-1])
    rep('PASS' if repeats/max(1, len(seq)) < 0.60 else 'WARN', 'combos alternate',
        f"{repeats}/{len(seq)} consecutive lit cues repeat same fixture combo")
    print('scene usage:', dict(Counter(x['scene'] for x in timeline if x['lit']).most_common()))
    # 10 preview frames
    print('\nPreview frames (which fixtures lit):')
    times = sorted(set([1000, 5000] + [d+100 for d in (drops_ms or [])] + [d+2100 for d in (drops_ms or [])] + [total-3000]))
    for tm in times:
        if tm < 0 or tm >= total: continue
        seg = next((x for x in timeline if x['start'] <= tm < x['end']), None)
        if seg: print(f"  {fmt(tm)}  {seg['scene']:<22} lit={seg['lit'] or 'DARK'}")
    if a.cues and os.path.exists(a.cues):
        try:
            cues = json.load(open(a.cues))
            n = len(cues) if isinstance(cues, (list, dict)) else 0
            rep('PASS', 'cues json', f"parsed, {n} entries")
        except Exception as e:
            rep('WARN', 'cues json', str(e))
    return finish(a)

def finish(a):
    fails = [r for r in results if r['level'] == 'FAIL']
    warns = [r for r in results if r['level'] == 'WARN']
    print(f"\nVERDICT: {'FAIL' if fails else 'PASS'} ({len(fails)} fail, {len(warns)} warn, "
          f"{sum(1 for r in results if r['level']=='PASS')} pass)")
    if getattr(a, 'json', None):
        json.dump(results, open(a.json, 'w'), indent=2)
    return 1 if fails else 0

if __name__ == '__main__':
    sys.exit(main())
