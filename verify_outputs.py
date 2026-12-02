#!/usr/bin/env python3
"""
Standalone verification script for PaperClef 12-Score Public-Domain OMR Benchmark v1.0.
Run via:
  uv run --with lxml --with music21 python3 verify_outputs.py
"""
import json
import sys
from pathlib import Path
from lxml import etree
import music21

ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / "assets"


def main() -> int:
    errors = []
    summary = json.loads((ROOT / "benchmark-v1-summary.json").read_text())
    items = summary.get("items", [])
    if len(items) != 12:
        errors.append(f"Expected 12 items in benchmark-v1-summary.json, got {len(items)}")

    for it in items:
        slug = it["slug"]
        xml_path = ASSETS / f"{slug}.musicxml"
        mid_path = ASSETS / f"{slug}.mid"
        if not xml_path.exists():
            errors.append(f"Missing MusicXML: {xml_path.name}")
            continue
        if not mid_path.exists():
            errors.append(f"Missing MIDI: {mid_path.name}")
            continue

        if it.get("inputUrl"):
            inp = ASSETS / f"{slug}-input.jpg"
            if not inp.exists():
                errors.append(f"Missing input JPG: {inp.name}")
        else:
            # Verify restricted external archival scans are NOT bundled
            for ext in ("jpg", "png", "pdf"):
                if (ASSETS / f"{slug}-input.{ext}").exists():
                    errors.append(f"LICENSE VIOLATION: external scan bundled for {slug}")

        doc = etree.parse(str(xml_path))
        mt = doc.getroot().findtext(".//movement-title") or ""
        if "__raw" in mt or not mt.strip():
            errors.append(f"Dirty or missing movement-title in {xml_path.name}: {mt!r}")

    # Bach tie continuity & partial-tie chord separation
    for bslug in ("02-bach-bwv66-clean", "06-bach-bwv66-aged-spine", "08-bach-bwv66-crease-scan"):
        mf = music21.midi.MidiFile()
        mf.open(str(ASSETS / f"{bslug}.mid"))
        mf.read()
        mf.close()
        tpq = mf.ticksPerQuarterNote
        onsets = set()
        for tr in mf.tracks[1:]:
            t = 0
            for ev in tr.events:
                if isinstance(ev, music21.midi.DeltaTime):
                    t += ev.time
                elif ev.type == music21.midi.ChannelVoiceMessages.NOTE_ON and ev.velocity > 0:
                    onsets.add((round(t / tpq, 3), ev.pitch))
        if (5.5, 73) in onsets or (13.5, 59) in onsets:
            errors.append(f"Tie retrigger found in {bslug}")
        if (30.0, 64) not in onsets or (31.0, 64) not in onsets:
            errors.append(f"Untied sibling E4 merged in {bslug}")

    # Haydn 4-part channels
    hdoc = etree.parse(str(ASSETS / "04-haydn-op74-clean.musicxml"))
    pnames = [sp.findtext("part-name") for sp in hdoc.findall(".//part-list/score-part")]
    if pnames != ["Violin 1", "Violin 2", "Viola", "Violoncello"]:
        errors.append(f"Unexpected Haydn part names: {pnames}")

    if errors:
        for e in errors:
            print("FAIL:", e)
        return 1
    print("PASS: All 12 benchmark outputs, PD licensing exclusions, MusicXML metadata, and MIDI checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
