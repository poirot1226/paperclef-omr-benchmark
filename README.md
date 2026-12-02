# PaperClef 12-Score Public-Domain OMR Benchmark v1.0

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](./LICENSE)
[![Live Benchmark](https://img.shields.io/badge/Live%20Report-paperclef.com-243266)](https://paperclef.com/how-we-handle-scanned-scores)

Reproducible Optical Music Recognition (OMR) accuracy and engraving dataset across **12 public-domain scores**—spanning clean typeset prints, tilted phone stand photos, compressed mobile scans, modern public-domain PDFs, and 19th-century archival editions.

Interactive report & live browser tester: **[https://paperclef.com/how-we-handle-scanned-scores](https://paperclef.com/how-we-handle-scanned-scores)**

---

## Key Findings (Benchmark v1.0)

- **Test Rig**: `HOMR 0.7.1` on NVIDIA T4 GPU + `Verovio 6.4` SVG engraving + `music21` rhythm-balance audit + W3C MusicXML 4.0 XSD sanitizer.
- **Ground-Truth Clean & Degraded Scans (`01`–`08`)**: **100.0% pitch F1** across all 8 scores (`3.4s`–`6.0s` per page), including `6.5°` tilted stand photos, spine shadows, fold creases, and JPEG compression.
- **Modern Public-Domain PDFs (`09`–`10`)**: Cleanly engraved in `5.9s`–`8.9s` with **4.2%–4.5%** rhythm-warning bars (`1/22` and `1/24` bars).
- **19th-Century Archival Scans (`11`–`12`)**: Honest failure boundaries documented—**30.8%–31.5%** rhythm-warning bars due to ink bleed, uneven staff lines, and dense romantic engraving (`Proofing advised` in MuseScore / Dorico).

---

## Benchmark Results Table

| # | Tier | Repertoire & Provenance | Elapsed | Notes | Result | Rhythm Warnings | Bundled Input | Outputs |
|---|---|---|---|---|---|---|---|---|
| `01` | Clean Print | Single-Staff Folk Melody (Air) | `3.4s` | `79 / 79` | `100.0%` | `2 / 16 bars (pickup)` | `assets/01-folk-air-clean-input.jpg` | `.musicxml` / `.mid` |
| `02` | Clean Print | Bach Chorale BWV 66.6 (Grand Staff) | `6.0s` | `178 / 178` | `100.0%` | `1 / 10 bars (pickup)` | `assets/02-bach-bwv66-clean-input.jpg` | `.musicxml` / `.mid` |
| `03` | Clean Print | Mozart Sonata K. 545 (Allegro) | `5.9s` | `191 / 191` | `100.0%` | `0 / 12 bars` | `assets/03-mozart-k545-clean-input.jpg` | `.musicxml` / `.mid` |
| `04` | Clean Print | Haydn String Quartet Op. 74 No. 1 (4 staves) | `5.3s` | `110 / 110` | `100.0%` | `0 / 8 bars (4 parts)` | `assets/04-haydn-op74-clean-input.jpg` | `.musicxml` / `.mid` |
| `05` | Phone Photo | 6.5° Tilted Stand Photo + Lamp Shadow | `3.4s` | `79 / 79` | `100.0%` | `2 / 16 bars` | `assets/05-folk-air-phone-skew-input.jpg` | `.musicxml` / `.mid` |
| `06` | Phone Photo | Aged Paper + Book-Spine Shadow (Bach) | `4.7s` | `178 / 178` | `100.0%` | `1 / 10 bars` | `assets/06-bach-bwv66-aged-spine-input.jpg` | `.musicxml` / `.mid` |
| `07` | Phone Photo | Compressed Low-Res Photo (Mozart) | `5.7s` | `191 / 191` | `100.0%` | `0 / 12 bars` | `assets/07-mozart-k545-compressed-input.jpg` | `.musicxml` / `.mid` |
| `08` | Home Scan | 3.8° Skew + Fold Crease + Dust (Bach) | `4.6s` | `178 / 178` | `100.0%` | `1 / 10 bars` | `assets/08-bach-bwv66-crease-scan-input.jpg` | `.musicxml` / `.mid` |
| `09` | Modern PDF | Beethoven — Für Elise (Page 1) | `5.9s` | `132 notes` | `Engraved cleanly` | `1 / 22 bars (4.5%)` | `assets/09-beethoven-fur-elise-pdf-input.jpg` | `.musicxml` / `.mid` |
| `10` | Modern PDF | Scott Joplin — Solace (Ragtime Piano) | `8.9s` | `355 notes` | `Engraved cleanly` | `1 / 24 bars (4.2%)` | `assets/10-joplin-solace-pdf-input.jpg` | `.musicxml` / `.mid` |
| `11` | Vintage Scan | Beethoven — Für Elise (1867 First Edition) | `4.5s` | `82 notes` | `Proofing advised` | `4 / 13 bars (30.8%)` | *Not re-hosted (see PROVENANCE.md)* | `.musicxml` / `.mid` |
| `12` | Vintage Scan | Beethoven — 3 Equali (1888 4-Part Score) | `15.9s` | `367 notes` | `Proofing advised` | `64 / 203 bars (31.5%)` | *Not re-hosted (see PROVENANCE.md)* | `.musicxml` / `.mid` |

---

## Licensing & Strict Public-Domain Provenance

Every item is documented in [`PROVENANCE.md`](./PROVENANCE.md) and [`benchmark-v1-summary.json`](./benchmark-v1-summary.json):
- Items `01`–`08` are self-engraved / `music21` corpus renders released under **CC0 / Public Domain**.
- Items `09`–`10` are **Public Domain (`PD-US`)** modern typesets from Wikimedia Commons / Mutopia.
- Items `11`–`12` reference 19th-century historical archival editions. **Original third-party scan images for items `11`–`12` are intentionally NOT redistributed** in this repository to respect archival/non-commercial scan terms; only PaperClef's generated CC0 `.musicxml` and `.mid` outputs are included.

---

## Verify Outputs Locally

Validate all 12 MusicXML outputs (titles, multi-part instrument mapping) and Standard MIDI outputs (key signatures, dynamics velocities, tied notes, 4-channel quartet layout):

```bash
uv run --with lxml --with music21 python3 verify_outputs.py
```

---

## Related Workflows

- [PaperClef PDF to MusicXML Converter](https://paperclef.com/pdf-to-musicxml)
- [PaperClef PDF to MIDI Converter](https://paperclef.com/pdf-to-midi)
- [PaperClef Sheet Music Scanner Methodology](https://paperclef.com/how-we-handle-scanned-scores)
