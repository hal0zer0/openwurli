#!/usr/bin/env python3
"""Onset check for the hammer-contact port (plan §6 step 4, decision 3; report-only).

The ear-gate renders (plan §5o step 9) started the free reed at its separation state from the first
sample (`render --modal-spec`): the reed jumped from rest to wherever the contact had left it. The engine
now plays the contact itself (the reed's motion while the felt touches it) and hands over to the free
reed without a step. This compares the two onsets, note for note, at the same strike.

Paths, per note and hammer speed:
- ear gate: `render --modal-spec`, the strike's separation state from the velocity response
  (velocity_response.py's saved modal specs: the 20-mode prototype, the ear gate's own path);
- engine: `render --hammer-speed`, the voice the plugin plays (the 7-mode port, the contact played).

Taps: the pickup output (preamp, power amp and speaker bypassed) and the full chain at the ear-gate
renders' settings (bench defaults).

Measure (Sensor Array, capture block): the ONSET EXCESS, the sample peak over the first ONSET_MS against
the sample peak over BODY_MS. A step or click at the first sample reads as an onset peak standing above
the note's own body; an attack that builds reads at or below it. Also |u(0)|, the ear-gate path's
displacement jump at its first sample, in units of the swing (from the modal spec, no render).

Usage:
    python3 -I tools/contact_onset_check.py VELOCITY_RESPONSE.json OUT.json --analyze ANALYZE [--bench B]
"""

import argparse
import json
import os
import subprocess
import tempfile

import numpy as np

NOTES = (33, 36, 41, 45, 48, 53, 60, 72, 84, 96)   # the ear gate's notes (plan §5o step 9)
SPEEDS_MS = (2.9, 1.4, 0.7)                        # ladder points nearest the ear gate's v_ff, v/2, v/4
RENDER_S = 0.5
ONSET_MS = 2.0                                     # the first-sample event and its pickup ring
BODY_MS = (20.0, 120.0)                            # the note's early body, past every contact (<= 6 T1)
TAPS = {"pickup": ["--no-preamp", "--no-poweramp", "--speaker", "0"], "chain": []}


def peak_dbfs(analyze, wav, skip_ms, window_ms):
    out = subprocess.run([analyze, wav, "--skip-ms", str(skip_ms), "--window-ms", str(window_ms), "--json"],
                         check=True, capture_output=True, text=True).stdout
    return json.loads(out)["capture"]["peak_dbfs"]


def onset_excess(analyze, wav):
    return (peak_dbfs(analyze, wav, 0, ONSET_MS)
            - peak_dbfs(analyze, wav, BODY_MS[0], BODY_MS[1] - BODY_MS[0]))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("velocity_response"), ap.add_argument("out")
    ap.add_argument("--bench", default="target/release/preamp-bench")
    ap.add_argument("--analyze", required=True, help="the Sensor Array's headless `analyze` binary")
    a = ap.parse_args()
    vr = json.load(open(a.velocity_response))
    rows = []
    with tempfile.TemporaryDirectory() as tmp:
        for midi in NOTES:
            for v in SPEEDS_MS:
                k = vr["speeds_ms"].index(v)
                ms = vr["notes"][str(midi)]["speeds"][k]["modal_spec"]
                u0 = float(np.sum(np.array(ms["amplitudes"]) * np.sin(np.array(ms["phases"]))))
                spec = os.path.join(tmp, "s.spec")
                with open(spec, "w") as fh:
                    for key in ("ratios", "amplitudes", "phases", "decay_db_s", "swing_mm"):
                        fh.write(key + " " + " ".join(f"{x:.9g}" for x in ms[key]) + "\n")
                row = dict(midi=midi, speed_ms=v, u0_re_swing=u0)
                for tap, flags in TAPS.items():
                    for path, how in (("ear_gate", ["--modal-spec", spec]),
                                      ("engine", ["--hammer-speed", str(v), "--no-mlp"])):
                        wav = os.path.join(tmp, f"{path}_{tap}.wav")
                        subprocess.run([a.bench, "render", "--note", str(midi), "--duration", str(RENDER_S),
                                        "--output", wav] + how + flags, check=True, capture_output=True)
                        row[f"{path}_{tap}_onset_excess_db"] = onset_excess(a.analyze, wav)
                rows.append(row)
                print(f"MIDI {midi} at {v} m/s: u(0) {u0:+.2f} swing; onset excess (dB) pickup "
                      f"{row['ear_gate_pickup_onset_excess_db']:+.1f} -> {row['engine_pickup_onset_excess_db']:+.1f}, "
                      f"chain {row['ear_gate_chain_onset_excess_db']:+.1f} -> {row['engine_chain_onset_excess_db']:+.1f}",
                      flush=True)
    summary = {}
    for tap in TAPS:
        for path in ("ear_gate", "engine"):
            x = np.array([r[f"{path}_{tap}_onset_excess_db"] for r in rows])
            summary[f"{path}_{tap}"] = dict(median=float(np.median(x)), max=float(x.max()),
                                            above_body=int((x > 0).sum()), n=len(x))
    json.dump(dict(notes=NOTES, speeds_ms=SPEEDS_MS, onset_ms=ONSET_MS, body_ms=BODY_MS, rows=rows,
                   summary=summary), open(a.out, "w"), indent=1)
    for k, s in summary.items():
        print(f"{k:18s} onset excess median {s['median']:+.1f} dB, max {s['max']:+.1f} dB, "
              f"{s['above_body']}/{s['n']} above the body")
    print(f"wrote {a.out}")


if __name__ == "__main__":
    main()
